import pandas as pd
import numpy as np
import io
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import BasicAuthentication
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .models import AnalysisRecord
from .serializers import AnalysisSerializer

# --- CONFIGURATION ---
SAFE_LIMITS = {
    'Pressure': {'max': 10.0, 'weight': 0.6},
    'Temperature': {'max': 100.0, 'weight': 0.4}
}

class SmartAnalysisEngine:
    @staticmethod
    def validate_csv(df):
        required = ['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature']
        missing = [col for col in required if col not in df.columns]
        if missing:
            raise ValueError(f"Missing columns: {', '.join(missing)}")
        if df.empty:
            raise ValueError("File is empty")
        
        # --- IMPROVED QUALITY SCORE ---
        # 1. Completeness (No empty cells)
        total_cells = df.size
        missing_cells = df.isnull().sum().sum()
        completeness = 1 - (missing_cells / total_cells)
        
        # 2. Uniqueness (No duplicates)
        uniqueness = 1 - (df.duplicated().sum() / len(df))
        
        # 3. Validity (No negative pressure/temp - Physics check)
        invalid_rows = df[(df['Pressure'] < 0) | (df['Temperature'] < -273)].shape[0]
        validity = 1 - (invalid_rows / len(df))

        # Weighted Score
        quality = (completeness * 0.4) + (uniqueness * 0.3) + (validity * 0.3)
        return round(quality * 100, 1)

    @staticmethod
    def calculate_health(row):
        p_score = min(100, (row['Pressure'] / SAFE_LIMITS['Pressure']['max']) * 100)
        t_score = min(100, (row['Temperature'] / SAFE_LIMITS['Temperature']['max']) * 100)
        penalty = (p_score * SAFE_LIMITS['Pressure']['weight']) + \
                  (t_score * SAFE_LIMITS['Temperature']['weight'])
        
        health = max(0, round(100 - penalty, 1))
        
        # Determine Primary Cause
        cause = "None"
        if health < 80:
            if p_score > t_score:
                cause = f"High Pressure ({row['Pressure']} Bar)"
            else:
                cause = f"Temp Deviation ({row['Temperature']} C)"
        
        return health, cause

    @staticmethod
    def generate_ai_insight(stats, alerts):
        insights = []
        if stats['avg_pressure'] > 8.0:
            insights.append("⚠️ High System Pressure detected. Inspect relief valves.")
        elif stats['avg_pressure'] < 2.0:
            insights.append("ℹ️ Low Pressure detected. Possible leakage or pump failure.")
        
        if alerts > 3:
            insights.append(f"🔴 CRITICAL: {alerts} units are at risk based on safety thresholds.")
        else:
            insights.append("✅ System operating within stable parameters.")
            
        return " ".join(insights)

class UploadAndAnalyzeView(APIView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser]

    def post(self, request):
        file_obj = request.FILES['file']
        try:
            if not file_obj.name.endswith('.csv'):
                return Response({"error": "Invalid file. Only .csv allowed"}, status=400)

            df = pd.read_csv(file_obj)
            quality_score = SmartAnalysisEngine.validate_csv(df)

            equipment_list = []
            alert_count = 0
            
            for index, row in df.iterrows():
                health, cause = SmartAnalysisEngine.calculate_health(row) # Now returns tuple
                status = "Optimal"
                if health < 50: status = "Critical"
                elif health < 80: status = "Warning"
                
                if status != "Optimal": alert_count += 1

                equipment_list.append({
                    "id": index,
                    "name": row['Equipment Name'],
                    "type": row['Type'],
                    "pressure": row['Pressure'],
                    "temp": row['Temperature'],
                    "health": health,
                    "status": status,
                    "primary_cause": cause # New Field
                })

            current_stats = {
                "total_count": len(df),
                "avg_pressure": round(df['Pressure'].mean(), 2),
                "avg_temp": round(df['Temperature'].mean(), 2),
                "type_distribution": df['Type'].value_counts().to_dict(),
                "quality_score": quality_score,
                "alert_count": alert_count
            }

            last_record = AnalysisRecord.objects.order_by('-uploaded_at').first()
            comparison = {}
            if last_record:
                old_stats = last_record.summary_data
                comparison = {
                    "pressure_change": round(current_stats['avg_pressure'] - old_stats.get('avg_pressure', 0), 2),
                    "count_change": current_stats['total_count'] - old_stats.get('total_count', 0)
                }

            ai_insight = SmartAnalysisEngine.generate_ai_insight(current_stats, alert_count)

            full_response = {
                **current_stats,
                "equipment_list": equipment_list,
                "comparison": comparison,
                "ai_insight": ai_insight,
            }

            records = AnalysisRecord.objects.order_by('-uploaded_at')
            if records.count() >= 5:
                records.last().delete()

            AnalysisRecord.objects.create(file=file_obj, summary_data=full_response)
            return Response(full_response)

        except Exception as e:
            return Response({"error": str(e)}, status=500)

class HistoryView(APIView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = AnalysisRecord.objects.order_by('-uploaded_at')[:5]
        return Response(AnalysisSerializer(records, many=True).data)

class GeneratePDFView(APIView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            latest_record = AnalysisRecord.objects.latest('uploaded_at')
            stats = latest_record.summary_data
        except AnalysisRecord.DoesNotExist:
            return Response({"error": "No data found"}, status=404)

        buffer = io.BytesIO()
        p = canvas.Canvas(buffer)
        
        p.setFont("Helvetica-Bold", 16)
        p.drawString(100, 800, f"Analysis Report - ID {latest_record.id}")
        p.setFont("Helvetica", 10)
        p.drawString(100, 780, f"Date: {latest_record.uploaded_at.strftime('%Y-%m-%d %H:%M')}")
        p.line(100, 770, 500, 770)
        
        y = 740
        p.drawString(100, y, f"Total Equipment: {stats.get('total_count', 0)}")
        p.drawString(100, y - 20, f"Avg Pressure: {stats.get('avg_pressure', 0)} Bar")
        p.drawString(100, y - 40, f"Avg Temperature: {stats.get('avg_temp', 0)} C")
        p.drawString(100, y - 60, f"Alerts Detected: {stats.get('alert_count', 0)}")
        
        y -= 100
        p.setFont("Helvetica-Bold", 12)
        p.drawString(100, y, "AI Insight:")
        p.setFont("Helvetica", 10)
        p.drawString(100, y - 20, str(stats.get('ai_insight', 'N/A')))

        p.showPage()
        p.save()
        
        buffer.seek(0)
        return HttpResponse(buffer, content_type='application/pdf')