"""
FastAPI application principal para el sistema de planes de nutrición BARF
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from .models import PetDataRequest
from .calculations import calculate_complete_plan
from .pdf_generator import create_pdf
from .constants import RAZAS_CANINAS, RAZAS_FELINAS, LISTA_PATOLOGIAS

app = FastAPI(
    title="Sistema de Planes de Nutrición BARF",
    description="API para generar planes de nutrición BARF personalizados",
    version="1.0.0"
)

# Configurar CORS para desarrollo local
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Endpoint raíz"""
    return {
        "message": "Sistema de Planes de Nutrición BARF API",
        "version": "1.0.0",
        "endpoints": {
            "breeds": "/api/breeds",
            "pathologies": "/api/pathologies",
            "generate_plan": "/api/generate-plan"
        }
    }


@app.get("/api/breeds")
async def get_breeds(especie: str = None):
    """
    Obtiene lista de razas según especie
    
    Args:
        especie: "Canino" o "Felino" (opcional, si no se especifica retorna ambas)
    
    Returns:
        Lista de razas
    """
    if especie is None:
        return {
            "canino": RAZAS_CANINAS,
            "felino": RAZAS_FELINAS
        }
    elif especie.lower() == "canino":
        return {"razas": RAZAS_CANINAS}
    elif especie.lower() == "felino":
        return {"razas": RAZAS_FELINAS}
    else:
        raise HTTPException(
            status_code=400,
            detail="Especie debe ser 'Canino' o 'Felino'"
        )


@app.get("/api/pathologies")
async def get_pathologies():
    """
    Obtiene lista de patologías disponibles
    
    Returns:
        Lista de patologías
    """
    return {"patologias": LISTA_PATOLOGIAS}


@app.post("/api/generate-plan")
async def generate_plan(pet_data: PetDataRequest):
    """
    Genera el plan nutricional completo en PDF
    
    Args:
        pet_data: Datos completos del paciente
    
    Returns:
        PDF binario con el plan nutricional
    """
    try:
        # Validar que si es hembra y tiene estado especial, sea hembra
        if pet_data.estado_fisiologico.estado != "Ninguno":
            if pet_data.perfil.sexo != "Hembra":
                raise HTTPException(
                    status_code=400,
                    detail="Solo las hembras pueden tener estados fisiológicos especiales (Gestante/Lactante)"
                )
        
        # Calcular plan completo
        plan_data = calculate_complete_plan(pet_data)
        
        # Preparar datos del perfil para el PDF
        perfil_dict = {
            "especie": pet_data.perfil.especie,
            "raza": pet_data.perfil.raza,
            "edad": pet_data.perfil.edad,
            "peso_kg": pet_data.perfil.peso_kg,
            "sexo": pet_data.perfil.sexo,
            "esterilizado": pet_data.perfil.esterilizado,
            "bcs": pet_data.evaluacion_fisica.bcs,
            "estilo_vida": pet_data.evaluacion_fisica.estilo_vida,
        }
        
        # Generar PDF
        nombre_mascota = pet_data.perfil.nombre or "Mascota"
        pdf_buffer = create_pdf(
            nombre_mascota=nombre_mascota,
            perfil=perfil_dict,
            racion_diaria=plan_data["racion_diaria"],
            lote_semanal=plan_data["lote_semanal"],
            plan_mensual=plan_data["plan_mensual"],
            plan_transicion=plan_data["plan_transicion"],
            formula_maestra=plan_data["formula_maestra"],
            suplementos=plan_data["suplementos"],
            ajustes_clinicos=plan_data["ajustes_clinicos"],
            der=plan_data["der"]
        )
        
        # Retornar PDF como respuesta
        return Response(
            content=pdf_buffer.read(),
            media_type="application/pdf",
            headers={
                "Content-Disposition": f'attachment; filename="plan_nutricion_{nombre_mascota.replace(" ", "_")}.pdf"'
            }
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error al generar el plan: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
