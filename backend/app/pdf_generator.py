"""
Generador de PDF profesional para planes de nutrición BARF
"""
from io import BytesIO
from datetime import datetime
from decimal import Decimal
from typing import Dict, List
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image, KeepTogether
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from .models import DailyRation, WeeklyLot, MonthlyPlan, TransitionPlan, IngredientAmount


def create_pdf(
    nombre_mascota: str,
    perfil: Dict,
    racion_diaria: List[IngredientAmount],
    lote_semanal: List[IngredientAmount],
    plan_mensual: List[IngredientAmount],
    plan_transicion: TransitionPlan,
    formula_maestra: Dict,
    suplementos: List[str],
    ajustes_clinicos: List[str],
    der: Decimal
) -> BytesIO:
    """
    Genera el PDF completo del plan de nutrición
    
    Returns:
        BytesIO con el contenido del PDF
    """
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )
    
    # Estilos
    styles = getSampleStyleSheet()
    
    # Estilos personalizados
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#0D9488'),  # Teal oscuro
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#14B8A6'),  # Teal principal
        spaceAfter=12,
        spaceBefore=20,
        fontName='Helvetica-Bold'
    )
    
    subheading_style = ParagraphStyle(
        'CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=14,
        textColor=colors.HexColor('#0D9488'),
        spaceAfter=8,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        leading=14,
        alignment=TA_JUSTIFY
    )
    
    # Contenido del PDF
    story = []
    
    # Portada / Título
    story.append(Paragraph("PLAN MAESTRO DE NUTRICIÓN", title_style))
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph(f"<b>Plan Personalizado para: {nombre_mascota}</b>", heading_style))
    story.append(Spacer(1, 0.3*inch))
    
    # Información del paciente
    info_paciente = [
        ["<b>Especie:</b>", perfil.get("especie", "N/A")],
        ["<b>Raza:</b>", perfil.get("raza", "N/A")],
        ["<b>Edad:</b>", f"{perfil.get('edad', 0)} años"],
        ["<b>Peso:</b>", f"{perfil.get('peso_kg', 0)} kg"],
        ["<b>Sexo:</b>", perfil.get("sexo", "N/A")],
        ["<b>Esterilizado:</b>", "Sí" if perfil.get("esterilizado", False) else "No"],
        ["<b>BCS:</b>", f"{perfil.get('bcs', 'N/A')}/5"],
        ["<b>Estilo de Vida:</b>", perfil.get("estilo_vida", "N/A")],
        ["<b>DER:</b>", f"{float(der):.2f} kcal/día"],
    ]
    
    info_table = Table(info_paciente, colWidths=[2*inch, 3*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E6FFFA')),  # Teal muy claro
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ]))
    
    story.append(info_table)
    story.append(PageBreak())
    
    # SECCIÓN A: DOSIFICACIÓN Y LOGÍSTICA DE COMPRA
    story.append(Paragraph("A. DOSIFICACIÓN Y LOGÍSTICA DE COMPRA", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Ración Diaria
    story.append(Paragraph("Ración Diaria", subheading_style))
    story.append(Spacer(1, 0.05*inch))
    
    diaria_data = [["<b>Ingrediente</b>", "<b>Categoría</b>", "<b>Gramos</b>"]]
    for ing in racion_diaria:
        diaria_data.append([
            ing.nombre,
            ing.categoria,
            f"{float(ing.cantidad_gramos):.2f} g"
        ])
    
    total_diario = sum(ing.cantidad_gramos for ing in racion_diaria)
    diaria_data.append([
        "<b>TOTAL</b>",
        "",
        f"<b>{float(total_diario):.2f} g</b>"
    ])
    
    diaria_table = Table(diaria_data, colWidths=[3*inch, 1.5*inch, 1*inch])
    diaria_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#14B8A6')),  # Teal principal
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('ALIGN', (2, 0), (2, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('FONTSIZE', (0, 1), (-1, -2), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#E6FFFA')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
    ]))
    
    story.append(diaria_table)
    story.append(Spacer(1, 0.2*inch))
    
    # Lote Semanal
    story.append(Paragraph("Lote Semanal (7 días)", subheading_style))
    story.append(Spacer(1, 0.05*inch))
    
    semanal_data = [["<b>Ingrediente</b>", "<b>Categoría</b>", "<b>Gramos (7 días)</b>"]]
    for ing in lote_semanal:
        semanal_data.append([
            ing.nombre,
            ing.categoria,
            f"{float(ing.cantidad_gramos):.2f} g"
        ])
    
    total_semanal = sum(ing.cantidad_gramos for ing in lote_semanal)
    semanal_data.append([
        "<b>TOTAL</b>",
        "",
        f"<b>{float(total_semanal):.2f} g</b>"
    ])
    
    semanal_table = Table(semanal_data, colWidths=[3*inch, 1.5*inch, 1.5*inch])
    semanal_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#14B8A6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('ALIGN', (2, 0), (2, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('FONTSIZE', (0, 1), (-1, -2), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#E6FFFA')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
    ]))
    
    story.append(semanal_table)
    story.append(Spacer(1, 0.2*inch))
    
    # Plan Mensual
    story.append(Paragraph("Plan Mensual (4 semanas)", subheading_style))
    story.append(Spacer(1, 0.05*inch))
    
    mensual_data = [["<b>Ingrediente</b>", "<b>Categoría</b>", "<b>Gramos (mensual)</b>"]]
    for ing in plan_mensual:
        mensual_data.append([
            ing.nombre,
            ing.categoria,
            f"{float(ing.cantidad_gramos):.2f} g"
        ])
    
    total_mensual = sum(ing.cantidad_gramos for ing in plan_mensual)
    mensual_data.append([
        "<b>TOTAL</b>",
        "",
        f"<b>{float(total_mensual):.2f} g</b>"
    ])
    
    mensual_table = Table(mensual_data, colWidths=[3*inch, 1.5*inch, 1.5*inch])
    mensual_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#14B8A6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('ALIGN', (2, 0), (2, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('FONTSIZE', (0, 1), (-1, -2), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#E6FFFA')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
    ]))
    
    story.append(mensual_table)
    story.append(PageBreak())
    
    # SECCIÓN B: RECETA ESTRUCTURADA
    story.append(Paragraph("B. RECETA ESTRUCTURADA", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Fórmula Maestra
    story.append(Paragraph("Fórmula Maestra", subheading_style))
    story.append(Spacer(1, 0.05*inch))
    
    formula_text = f"""
    <b>Distribución BARF (Billinghurst):</b><br/>
    • Huesos carnosos molidos: {formula_maestra.get('huesos_carnosos', 0):.2f} g ({formula_maestra.get('huesos_carnosos', 0)/formula_maestra.get('total_gramos_diarios', 1)*100:.1f}%)<br/>
    • Carne magra: {formula_maestra.get('carne_magra', 0):.2f} g ({formula_maestra.get('carne_magra', 0)/formula_maestra.get('total_gramos_diarios', 1)*100:.1f}%)<br/>
    • Vísceras: {formula_maestra.get('vísceras', 0):.2f} g ({formula_maestra.get('vísceras', 0)/formula_maestra.get('total_gramos_diarios', 1)*100:.1f}%)<br/>
    • Frutas y Vegetales: {formula_maestra.get('vegetales_frutas', 0):.2f} g ({formula_maestra.get('vegetales_frutas', 0)/formula_maestra.get('total_gramos_diarios', 1)*100:.1f}%)<br/>
    <br/>
    <b>Energía Diaria (DER):</b> {formula_maestra.get('der_kcal', 0):.2f} kcal/día<br/>
    <b>Total Diario:</b> {formula_maestra.get('total_gramos_diarios', 0):.2f} g
    """
    
    story.append(Paragraph(formula_text, normal_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Procesamiento
    story.append(Paragraph("Procesamiento", subheading_style))
    story.append(Spacer(1, 0.05*inch))
    
    procesamiento_text = """
    <b>Instrucciones de preparación:</b><br/>
    <br/>
    1. <b>Huesos carnosos:</b> Deben estar molidos finamente. Nunca dar huesos enteros que puedan astillarse.<br/>
    <br/>
    2. <b>Carne magra:</b> Puede servirse cruda o ligeramente cocida. Si es la primera vez, comenzar con pequeñas cantidades cocidas.<br/>
    <br/>
    3. <b>Vísceras:</b> El hígado debe constituir aproximadamente el 5% del total. Las vísceras deben estar frescas y de calidad.<br/>
    <br/>
    4. <b>Vegetales y Frutas:</b> Deben ser triturados o procesados al vapor para facilitar la digestión. Los vegetales crudos enteros no son digeribles por perros y gatos.<br/>
    <br/>
    5. <b>Mezcla:</b> Combinar todos los ingredientes según las proporciones indicadas. Mezclar bien antes de servir.
    """
    
    story.append(Paragraph(procesamiento_text, normal_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Suplementación Terapéutica
    if suplementos:
        story.append(Paragraph("Suplementación Terapéutica", subheading_style))
        story.append(Spacer(1, 0.05*inch))
        
        suplementos_text = "<b>Suplementos recomendados según patología:</b><br/><br/>"
        for suplemento in suplementos:
            suplementos_text += f"• {suplemento}<br/>"
        
        story.append(Paragraph(suplementos_text, normal_style))
        story.append(Spacer(1, 0.2*inch))
    
    # Ajustes Clínicos
    if ajustes_clinicos:
        story.append(Paragraph("Ajustes Clínicos Aplicados", subheading_style))
        story.append(Spacer(1, 0.05*inch))
        
        ajustes_text = ""
        for ajuste in ajustes_clinicos:
            ajustes_text += f"• {ajuste}<br/>"
        
        story.append(Paragraph(ajustes_text, normal_style))
    
    story.append(PageBreak())
    
    # SECCIÓN C: LOGÍSTICA Y MANEJO SEGURO
    story.append(Paragraph("C. LOGÍSTICA Y MANEJO SEGURO (SEGURIDAD ALIMENTARIA)", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    seguridad_text = """
    <b>Cadena de Frío:</b><br/>
    • Todos los ingredientes de origen animal deben congelarse a -20°C por un mínimo de 72 horas antes del consumo.<br/>
    • Esto elimina parásitos potenciales (Toxoplasma, Trichinella, etc.).<br/>
    • Mantener la cadena de frío desde la compra hasta el consumo.<br/>
    <br/>
    <b>Descongelación:</b><br/>
    • <b>PROHIBIDO usar microondas</b> para descongelar, ya que puede cocinar parcialmente la carne y alterar nutrientes.<br/>
    • Descongelar en refrigerador (4°C) durante 24 horas antes del consumo.<br/>
    • Nunca descongelar a temperatura ambiente.<br/>
    <br/>
    <b>Vida Útil:</b><br/>
    • <b>Congelador (-20°C):</b> Hasta 3 meses manteniendo calidad nutricional.<br/>
    • <b>Refrigerador (4°C):</b> Máximo 48 horas después de descongelado.<br/>
    • Desechar cualquier alimento que presente olor, color o textura anormal.<br/>
    <br/>
    <b>Higiene:</b><br/>
    • Lavar manos, superficies y utensilios con agua caliente y jabón después de manipular carne cruda.<br/>
    • Usar tablas de cortar y utensilios dedicados exclusivamente para la dieta BARF.<br/>
    • Evitar contaminación cruzada con alimentos humanos.
    """
    
    story.append(Paragraph(seguridad_text, normal_style))
    story.append(PageBreak())
    
    # SECCIÓN D: GUÍA DE TRANSICIÓN DINÁMICA
    story.append(Paragraph("D. GUÍA DE TRANSICIÓN DINÁMICA", heading_style))
    story.append(Spacer(1, 0.1*inch))
    
    transicion_text = f"""
    Transición de <b>{plan_transicion.dieta_actual}</b> a <b>{plan_transicion.nueva_dieta}</b><br/>
    <br/>
    Esta transición debe realizarse gradualmente durante {len(plan_transicion.dias)} días para evitar problemas digestivos.
    """
    
    story.append(Paragraph(transicion_text, normal_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Tabla de transición
    transicion_data = [
        ["<b>Día</b>", "<b>% Dieta Actual</b>", "<b>% Nueva Dieta</b>", "<b>Gramos Dieta Actual</b>", "<b>Gramos Nueva Dieta</b>"]
    ]
    
    for dia in plan_transicion.dias:
        transicion_data.append([
            f"Día {dia.dia}",
            f"{float(dia.porcentaje_dieta_actual):.1f}%",
            f"{float(dia.porcentaje_nueva_dieta):.1f}%",
            f"{float(dia.gramos_dieta_actual):.2f} g",
            f"{float(dia.gramos_nueva_dieta):.2f} g"
        ])
    
    transicion_table = Table(transicion_data, colWidths=[0.8*inch, 1.2*inch, 1.2*inch, 1.4*inch, 1.4*inch])
    transicion_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#14B8A6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F0FDFA')]),
    ]))
    
    story.append(transicion_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Footer con disclaimer y espacio para firma
    disclaimer_text = """
    <b>DISCLAIMER LEGAL:</b><br/>
    Este documento es una guía educativa basada en la bibliografía de Ian Billinghurst y Linda Case. 
    No sustituye la consulta veterinaria profesional. El manejo de carne cruda requiere protocolos 
    de higiene estricta para evitar zoonosis. Este plan ha sido generado de forma automatizada y 
    debe ser revisado y aprobado por un médico veterinario antes de su implementación.
    """
    
    story.append(Paragraph(disclaimer_text, ParagraphStyle(
        'Disclaimer',
        parent=normal_style,
        fontSize=9,
        textColor=colors.grey,
        alignment=TA_JUSTIFY,
        borderPadding=10,
        backColor=colors.HexColor('#F9FAFB')
    )))
    
    story.append(Spacer(1, 0.3*inch))
    
    # Espacio para firma
    firma_text = """
    <b>Validación Veterinaria:</b><br/>
    <br/>
    Firma del Médico Veterinario: _________________________<br/>
    <br/>
    Nombre: _________________________<br/>
    <br/>
    Cédula Profesional: _________________________<br/>
    <br/>
    Fecha: _________________________
    """
    
    story.append(Paragraph(firma_text, normal_style))
    
    # Construir PDF con watermark
    def on_page(canvas_obj, doc_obj):
        add_watermark(canvas_obj, doc_obj, nombre_mascota)
    
    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    
    buffer.seek(0)
    return buffer


def add_watermark(canvas_obj, doc, nombre_mascota=None):
    """
    Agrega watermark a cada página
    """
    canvas_obj.saveState()
    canvas_obj.setFont('Helvetica', 60)
    canvas_obj.setFillColor(colors.HexColor('#E6FFFA'), alpha=0.1)
    canvas_obj.rotate(45)
    watermark_text = f"Plan Personalizado para {nombre_mascota or 'Mascota'}"
    canvas_obj.drawString(200, 100, watermark_text)
    canvas_obj.restoreState()
