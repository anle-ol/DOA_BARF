"""
Modelos Pydantic para el sistema de planes de nutrición BARF
"""
from typing import List, Optional, Literal
from pydantic import BaseModel, Field, validator
from decimal import Decimal


class BasicProfile(BaseModel):
    """Perfil básico de la mascota"""
    especie: Literal["Canino", "Felino"] = Field(..., description="Especie de la mascota")
    edad: float = Field(..., gt=0, le=30, description="Edad en años")
    raza: str = Field(..., min_length=1, description="Raza de la mascota")
    sexo: Literal["Macho", "Hembra"] = Field(..., description="Sexo de la mascota")
    esterilizado: bool = Field(..., description="Si está esterilizado")
    nombre: Optional[str] = Field(None, description="Nombre de la mascota")
    peso_kg: float = Field(..., gt=0, le=100, description="Peso en kilogramos")


class PhysiologicalState(BaseModel):
    """Estado fisiológico para hembras"""
    estado: Literal["Gestante", "Lactante", "Ninguno"] = Field(
        default="Ninguno",
        description="Estado fisiológico de hembras"
    )

    @validator('estado')
    def validate_physiological_state(cls, v, values):
        """Validar que solo hembras pueden tener estados especiales"""
        # Esta validación se hará en el endpoint
        return v


class PhysicalEvaluation(BaseModel):
    """Evaluación física de la mascota"""
    bcs: int = Field(..., ge=1, le=5, description="Body Condition Score (1-5)")
    estilo_vida: Literal["Sedentario", "Activo", "Atleta"] = Field(
        ...,
        description="Estilo de vida de la mascota"
    )

    @property
    def k_factor(self) -> float:
        """Factor K según estilo de vida (Linda Case)"""
        factors = {
            "Sedentario": 1.0,
            "Activo": 1.6,
            "Atleta": 2.0
        }
        return factors.get(self.estilo_vida, 1.0)


class ClinicalData(BaseModel):
    """Datos clínicos de la mascota"""
    patologias: List[str] = Field(
        default_factory=list,
        description="Lista de patologías presentes"
    )
    alergias_carnes: List[str] = Field(
        default_factory=list,
        description="Lista de carnes a excluir por alergia"
    )
    alergias_frutas: List[str] = Field(
        default_factory=list,
        description="Lista de frutas a excluir por alergia"
    )
    alergias_vegetales: List[str] = Field(
        default_factory=list,
        description="Lista de vegetales a excluir por alergia"
    )

    @property
    def todas_alergias(self) -> List[str]:
        """Obtener todas las alergias en una lista"""
        return self.alergias_carnes + self.alergias_frutas + self.alergias_vegetales


class DietHistory(BaseModel):
    """Historial de dieta actual"""
    dieta_actual: Literal["Concentrado", "Cocinado", "BARF"] = Field(
        ...,
        description="Tipo de dieta actual"
    )


class PetDataRequest(BaseModel):
    """Modelo consolidado con todos los datos del paciente"""
    perfil: BasicProfile
    estado_fisiologico: PhysiologicalState = Field(default_factory=lambda: PhysiologicalState())
    evaluacion_fisica: PhysicalEvaluation
    datos_clinicos: ClinicalData = Field(default_factory=lambda: ClinicalData())
    historial_dieta: DietHistory


# Modelos de respuesta para dosificación
class IngredientAmount(BaseModel):
    """Cantidad de un ingrediente"""
    nombre: str
    cantidad_gramos: Decimal
    categoria: Literal["Huesos", "Carne", "Vísceras", "Vegetales", "Suplementos"]


class DailyRation(BaseModel):
    """Ración diaria completa"""
    fecha: Optional[str] = None
    ingredientes: List[IngredientAmount]
    total_gramos: Decimal
    energia_kcal: Decimal


class WeeklyLot(BaseModel):
    """Lote semanal consolidado"""
    ingredientes: List[IngredientAmount]
    total_gramos: Decimal
    dias: int = 7


class MonthlyPlan(BaseModel):
    """Plan mensual consolidado"""
    ingredientes: List[IngredientAmount]
    total_gramos: Decimal
    semanas: int = 4


class TransitionDay(BaseModel):
    """Un día de la transición"""
    dia: int
    porcentaje_dieta_actual: Decimal
    porcentaje_nueva_dieta: Decimal
    gramos_dieta_actual: Decimal
    gramos_nueva_dieta: Decimal


class TransitionPlan(BaseModel):
    """Plan de transición completo"""
    dias: List[TransitionDay]
    dieta_actual: str
    nueva_dieta: str


class NutritionPlanResponse(BaseModel):
    """Respuesta completa del plan nutricional"""
    nombre_mascota: str
    racion_diaria: DailyRation
    lote_semanal: WeeklyLot
    plan_mensual: MonthlyPlan
    plan_transicion: TransitionPlan
    formula_maestra: dict
    suplementacion: List[str]
    ajustes_clinicos: List[str]
