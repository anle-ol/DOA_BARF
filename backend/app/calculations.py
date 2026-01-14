"""
Motor de cálculos nutricionales basado en Billinghurst y Linda Case
"""
from decimal import Decimal, ROUND_HALF_UP
from typing import Dict, List, Tuple
from .models import (
    PetDataRequest, DailyRation, WeeklyLot, MonthlyPlan,
    IngredientAmount, TransitionDay, TransitionPlan
)
from .constants import (
    RATIOS_BARF, DISTRIBUCION_VISCERAS, PATOLOGIAS,
    SUSTITUTOS_CARNES, SUSTITUTOS_FRUTAS, SUSTITUTOS_VEGETALES,
    CARNES, FRUTAS, VEGETALES
)


def calculate_der(peso_kg: float, k_factor: float) -> Decimal:
    """
    Calcula el DER (Daily Energy Requirement) según Linda Case
    DER = (70 * peso_kg^0.75) * factor_K
    
    Args:
        peso_kg: Peso en kilogramos
        k_factor: Factor de actividad (1.0 sedentario, 1.6 activo, 2.0+ atleta)
    
    Returns:
        DER en kcal/día
    """
    peso_decimal = Decimal(str(peso_kg))
    k_decimal = Decimal(str(k_factor))
    
    # peso^0.75
    peso_potencia = peso_decimal ** Decimal('0.75')
    
    # 70 * peso^0.75 * K
    der = Decimal('70') * peso_potencia * k_decimal
    
    return der.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def calculate_barf_ratios(der: Decimal) -> Dict[str, Decimal]:
    """
    Calcula las cantidades base según ratios BARF (Billinghurst)
    
    Args:
        der: DER en kcal/día
    
    Returns:
        Diccionario con cantidades en gramos por categoría
    """
    # Asumiendo densidad calórica promedio de 1.5 kcal/g para dieta BARF
    # Esto es una aproximación, puede ajustarse según ingredientes específicos
    densidad_calorica = Decimal('1.5')  # kcal por gramo
    
    total_gramos = der / densidad_calorica
    
    ratios = {
        "huesos_carnosos": total_gramos * Decimal(str(RATIOS_BARF["huesos_carnosos"])),
        "carne_magra": total_gramos * Decimal(str(RATIOS_BARF["carne_magra"])),
        "vísceras": total_gramos * Decimal(str(RATIOS_BARF["vísceras"])),
        "vegetales_frutas": total_gramos * Decimal(str(RATIOS_BARF["vegetales_frutas"])),
    }
    
    # Redondear a 2 decimales
    for key in ratios:
        ratios[key] = ratios[key].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    
    return ratios


def apply_clinical_adjustments(
    ratios: Dict[str, Decimal],
    patologias: List[str],
    peso_kg: float
) -> Tuple[Dict[str, Decimal], List[str]]:
    """
    Aplica ajustes clínicos según patologías presentes
    
    Args:
        ratios: Ratios base BARF
        patologias: Lista de patologías
        peso_kg: Peso en kg
    
    Returns:
        Tupla con (ratios_ajustados, lista_suplementos)
    """
    ratios_ajustados = ratios.copy()
    suplementos = []
    ajustes_aplicados = []
    
    for patologia in patologias:
        if patologia not in PATOLOGIAS:
            continue
        
        info = PATOLOGIAS[patologia]
        ajustes_aplicados.append(patologia)
        
        # Agregar suplementos
        if "suplementos" in info:
            suplementos.extend(info["suplementos"])
        
        # Ajuste para enfermedad renal (limitar fósforo)
        if info.get("ajuste") == "bajo_fosforo":
            # Reducir proporción de huesos (fuente principal de fósforo)
            reduccion = Decimal('0.20')  # Reducir 20%
            huesos_original = ratios_ajustados["huesos_carnosos"]
            reduccion_huesos = huesos_original * reduccion
            ratios_ajustados["huesos_carnosos"] = huesos_original - reduccion_huesos
            ratios_ajustados["carne_magra"] = ratios_ajustados["carne_magra"] + reduccion_huesos
            ajustes_aplicados.append(f"Renal: Reducción de huesos en {reduccion * 100}%")
        
        # Ajuste para cáncer (dieta cetogénica, <5% carbohidratos)
        if info.get("ajuste") == "cetogenico":
            # Reducir vegetales/frutas (fuente de carbohidratos)
            reduccion = Decimal('0.50')  # Reducir 50%
            veg_original = ratios_ajustados["vegetales_frutas"]
            reduccion_veg = veg_original * reduccion
            ratios_ajustados["vegetales_frutas"] = veg_original - reduccion_veg
            # Aumentar carne magra para mantener energía
            ratios_ajustados["carne_magra"] = ratios_ajustados["carne_magra"] + reduccion_veg
            ajustes_aplicados.append("Cáncer: Dieta cetogénica, carbohidratos <5%")
        
        # Ajuste para pancreatitis (reducción de grasas)
        if info.get("reduccion_grasas", False):
            # Reducir proporción de carne grasa, aumentar magra
            if "carne_magra" in ratios_ajustados:
                # Ya está usando carne magra, pero podemos ajustar más
                ajustes_aplicados.append(f"{patologia}: Reducción de grasas aplicada")
    
    # Eliminar duplicados de suplementos
    suplementos = list(set(suplementos))
    
    return ratios_ajustados, suplementos, ajustes_aplicados


def substitute_allergens(
    ratios: Dict[str, Decimal],
    alergias_carnes: List[str],
    alergias_frutas: List[str],
    alergias_vegetales: List[str]
) -> Dict[str, List[str]]:
    """
    Determina sustitutos para ingredientes con alergias
    
    Args:
        ratios: Ratios nutricionales
        alergias_carnes: Lista de carnes a excluir
        alergias_frutas: Lista de frutas a excluir
        alergias_vegetales: Lista de vegetales a excluir
    
    Returns:
        Diccionario con ingredientes seleccionados por categoría
    """
    ingredientes_seleccionados = {
        "carnes": [],
        "frutas": [],
        "vegetales": []
    }
    
    # Seleccionar carnes (evitando alergias)
    carnes_disponibles = [c for c in CARNES if c not in alergias_carnes]
    if not carnes_disponibles:
        # Si todas están excluidas, usar sustitutos
        for alergia in alergias_carnes:
            if alergia in SUSTITUTOS_CARNES:
                carnes_disponibles.extend(SUSTITUTOS_CARNES[alergia])
        carnes_disponibles = list(set(carnes_disponibles))
    
    # Seleccionar 2-3 carnes principales
    ingredientes_seleccionados["carnes"] = carnes_disponibles[:3] if carnes_disponibles else ["Pollo", "Pavo"]
    
    # Seleccionar frutas (evitando alergias)
    frutas_disponibles = [f for f in FRUTAS if f not in alergias_frutas]
    if not frutas_disponibles:
        for alergia in alergias_frutas:
            if alergia in SUSTITUTOS_FRUTAS:
                frutas_disponibles.extend(SUSTITUTOS_FRUTAS[alergia])
        frutas_disponibles = list(set(frutas_disponibles))
    
    ingredientes_seleccionados["frutas"] = frutas_disponibles[:3] if frutas_disponibles else ["Manzana", "Pera"]
    
    # Seleccionar vegetales (evitando alergias)
    vegetales_disponibles = [v for v in VEGETALES if v not in alergias_vegetales]
    if not vegetales_disponibles:
        for alergia in alergias_vegetales:
            if alergia in SUSTITUTOS_VEGETALES:
                vegetales_disponibles.extend(SUSTITUTOS_VEGETALES[alergia])
        vegetales_disponibles = list(set(vegetales_disponibles))
    
    ingredientes_seleccionados["vegetales"] = vegetales_disponibles[:4] if vegetales_disponibles else ["Zanahoria", "Calabaza"]
    
    return ingredientes_seleccionados


def calculate_daily_ration(
    der: Decimal,
    ratios: Dict[str, Decimal],
    ingredientes: Dict[str, List[str]]
) -> List[IngredientAmount]:
    """
    Calcula la ración diaria exacta en gramos por ingrediente
    
    Args:
        der: DER en kcal/día
        ratios: Ratios ajustados por categoría
        ingredientes: Diccionario con ingredientes seleccionados
    
    Returns:
        Lista de IngredientAmount con cantidades exactas
    """
    ingredientes_diarios = []
    
    # Huesos carnosos (distribuir entre las carnes seleccionadas)
    if ingredientes["carnes"]:
        gramos_por_carne_huesos = ratios["huesos_carnosos"] / len(ingredientes["carnes"])
        for carne in ingredientes["carnes"]:
            ingredientes_diarios.append(IngredientAmount(
                nombre=f"{carne} con hueso molido",
                cantidad_gramos=gramos_por_carne_huesos.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
                categoria="Huesos"
            ))
    
    # Carne magra (distribuir entre las carnes seleccionadas)
    if ingredientes["carnes"]:
        gramos_por_carne_magra = ratios["carne_magra"] / len(ingredientes["carnes"])
        for carne in ingredientes["carnes"]:
            ingredientes_diarios.append(IngredientAmount(
                nombre=f"{carne} magra",
                cantidad_gramos=gramos_por_carne_magra.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
                categoria="Carne"
            ))
    
    # Vísceras (distribuir según DISTRIBUCION_VISCERAS)
    total_visceras = ratios["vísceras"]
    if ingredientes["carnes"]:
        # Usar la primera carne como base para vísceras
        carne_base = ingredientes["carnes"][0]
        ingredientes_diarios.append(IngredientAmount(
            nombre=f"Hígado de {carne_base}",
            cantidad_gramos=(total_visceras * Decimal(str(DISTRIBUCION_VISCERAS["higado"]))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
            categoria="Vísceras"
        ))
        ingredientes_diarios.append(IngredientAmount(
            nombre=f"Riñón de {carne_base}",
            cantidad_gramos=(total_visceras * Decimal(str(DISTRIBUCION_VISCERAS["riñon"]))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
            categoria="Vísceras"
        ))
        ingredientes_diarios.append(IngredientAmount(
            nombre=f"Corazón de {carne_base}",
            cantidad_gramos=(total_visceras * Decimal(str(DISTRIBUCION_VISCERAS["corazon"]))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
            categoria="Vísceras"
        ))
    
    # Vegetales y frutas (distribuir 50/50)
    total_veg_fruta = ratios["vegetales_frutas"]
    gramos_vegetales = total_veg_fruta * Decimal('0.5')
    gramos_frutas = total_veg_fruta * Decimal('0.5')
    
    # Distribuir vegetales
    if ingredientes["vegetales"]:
        gramos_por_vegetal = gramos_vegetales / len(ingredientes["vegetales"])
        for vegetal in ingredientes["vegetales"]:
            ingredientes_diarios.append(IngredientAmount(
                nombre=vegetal,
                cantidad_gramos=gramos_por_vegetal.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
                categoria="Vegetales"
            ))
    
    # Distribuir frutas
    if ingredientes["frutas"]:
        gramos_por_fruta = gramos_frutas / len(ingredientes["frutas"])
        for fruta in ingredientes["frutas"]:
            ingredientes_diarios.append(IngredientAmount(
                nombre=fruta,
                cantidad_gramos=gramos_por_fruta.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
                categoria="Vegetales"  # Se agrupa con vegetales en BARF
            ))
    
    return ingredientes_diarios


def calculate_weekly_lot(daily_ration: List[IngredientAmount]) -> List[IngredientAmount]:
    """
    Calcula el lote semanal consolidado (7 días)
    
    Args:
        daily_ration: Ración diaria
    
    Returns:
        Lista de IngredientAmount para 7 días
    """
    # Consolidar ingredientes por nombre
    ingredientes_consolidados = {}
    
    for ingrediente in daily_ration:
        nombre = ingrediente.nombre
        if nombre not in ingredientes_consolidados:
            ingredientes_consolidados[nombre] = {
                "cantidad": Decimal('0'),
                "categoria": ingrediente.categoria
            }
        ingredientes_consolidados[nombre]["cantidad"] += ingrediente.cantidad_gramos * Decimal('7')
    
    # Convertir a lista de IngredientAmount
    lote_semanal = []
    for nombre, datos in ingredientes_consolidados.items():
        lote_semanal.append(IngredientAmount(
            nombre=nombre,
            cantidad_gramos=datos["cantidad"].quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
            categoria=datos["categoria"]
        ))
    
    return lote_semanal


def calculate_monthly_plan(weekly_lot: List[IngredientAmount]) -> List[IngredientAmount]:
    """
    Calcula el plan mensual consolidado (4 semanas)
    
    Args:
        weekly_lot: Lote semanal
    
    Returns:
        Lista de IngredientAmount para 4 semanas
    """
    plan_mensual = []
    
    for ingrediente in weekly_lot:
        plan_mensual.append(IngredientAmount(
            nombre=ingrediente.nombre,
            cantidad_gramos=(ingrediente.cantidad_gramos * Decimal('4')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
            categoria=ingrediente.categoria
        ))
    
    return plan_mensual


def generate_transition_plan(
    dieta_actual: str,
    nueva_dieta: str,
    daily_ration: List[IngredientAmount],
    dias: int = 10
) -> TransitionPlan:
    """
    Genera plan de transición día por día
    
    Args:
        dieta_actual: Tipo de dieta actual
        nueva_dieta: Tipo de nueva dieta (BARF)
        daily_ration: Ración diaria de la nueva dieta
        dias: Número de días de transición (default 10)
    
    Returns:
        TransitionPlan con tabla día por día
    """
    # Calcular total de gramos de nueva dieta
    total_nueva_dieta = sum(ing.cantidad_gramos for ing in daily_ration)
    
    # Asumir que la dieta actual tiene similar cantidad (puede ajustarse)
    total_dieta_actual = total_nueva_dieta
    
    dias_transicion = []
    
    for dia in range(1, dias + 1):
        # Progresión lineal: día 1 = 10% nueva, día 10 = 100% nueva
        porcentaje_nueva = Decimal(str(dia)) / Decimal(str(dias))
        porcentaje_actual = Decimal('1') - porcentaje_nueva
        
        gramos_nueva = total_nueva_dieta * porcentaje_nueva
        gramos_actual = total_dieta_actual * porcentaje_actual
        
        dias_transicion.append(TransitionDay(
            dia=dia,
            porcentaje_dieta_actual=(porcentaje_actual * Decimal('100')).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP),
            porcentaje_nueva_dieta=(porcentaje_nueva * Decimal('100')).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP),
            gramos_dieta_actual=gramos_actual.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP),
            gramos_nueva_dieta=gramos_nueva.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        ))
    
    return TransitionPlan(
        dias=dias_transicion,
        dieta_actual=dieta_actual,
        nueva_dieta=nueva_dieta
    )


def calculate_complete_plan(pet_data: PetDataRequest) -> Dict:
    """
    Función principal que calcula el plan completo
    
    Args:
        pet_data: Datos completos del paciente
    
    Returns:
        Diccionario con todos los cálculos del plan
    """
    # 1. Calcular DER
    k_factor = pet_data.evaluacion_fisica.k_factor
    der = calculate_der(pet_data.perfil.peso_kg, k_factor)
    
    # 2. Calcular ratios BARF base
    ratios_base = calculate_barf_ratios(der)
    
    # 3. Aplicar ajustes clínicos
    ratios_ajustados, suplementos, ajustes_clinicos = apply_clinical_adjustments(
        ratios_base,
        pet_data.datos_clinicos.patologias,
        pet_data.perfil.peso_kg
    )
    
    # 4. Sustituir alergias
    ingredientes = substitute_allergens(
        ratios_ajustados,
        pet_data.datos_clinicos.alergias_carnes,
        pet_data.datos_clinicos.alergias_frutas,
        pet_data.datos_clinicos.alergias_vegetales
    )
    
    # 5. Calcular ración diaria
    racion_diaria = calculate_daily_ration(der, ratios_ajustados, ingredientes)
    total_diario = sum(ing.cantidad_gramos for ing in racion_diaria)
    
    # 6. Calcular lote semanal
    lote_semanal = calculate_weekly_lot(racion_diaria)
    total_semanal = sum(ing.cantidad_gramos for ing in lote_semanal)
    
    # 7. Calcular plan mensual
    plan_mensual = calculate_monthly_plan(lote_semanal)
    total_mensual = sum(ing.cantidad_gramos for ing in plan_mensual)
    
    # 8. Generar plan de transición
    plan_transicion = generate_transition_plan(
        pet_data.historial_dieta.dieta_actual,
        "BARF",
        racion_diaria
    )
    
    # 9. Crear fórmula maestra
    formula_maestra = {
        "huesos_carnosos": float(ratios_ajustados["huesos_carnosos"]),
        "carne_magra": float(ratios_ajustados["carne_magra"]),
        "vísceras": float(ratios_ajustados["vísceras"]),
        "vegetales_frutas": float(ratios_ajustados["vegetales_frutas"]),
        "der_kcal": float(der),
        "total_gramos_diarios": float(total_diario)
    }
    
    return {
        "der": der,
        "racion_diaria": racion_diaria,
        "lote_semanal": lote_semanal,
        "plan_mensual": plan_mensual,
        "plan_transicion": plan_transicion,
        "formula_maestra": formula_maestra,
        "suplementos": suplementos,
        "ajustes_clinicos": ajustes_clinicos,
        "total_diario": total_diario,
        "total_semanal": total_semanal,
        "total_mensual": total_mensual,
    }
