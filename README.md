# AI Scientific Agent

**Convierte cualquier agente de IA en un científico de IA**

Una biblioteca completa y potente de agentes de IA diseñada para la investigación científica. Incluye 165 habilidades validadas y acceso a más de 100 bases de datos científicas que abarcan biología, química, física, astronomía y más.

## 🌟 Características Principales

- **165 Habilidades Científicas Validadas**: Operaciones predefinidas y optimizadas para investigación
- **100+ Bases de Datos Científicas**: Acceso integrado a PubMed, UniProt, PDB, Chemical Abstracts, y más
- **Múltiples Dominios Científicos**: Biología, Química, Física, Astronomía, Neurociencia, etc.
- **Procesamiento de Lenguaje Natural**: Extracción inteligente de información de artículos científicos
- **Análisis de Datos Avanzado**: Estadísticas, visualización y modelado predictivo
- **API REST Escalable**: Interfaz moderna y fácil de usar
- **Integración con LLMs**: Soporta OpenAI, LLaMA, y otros modelos
- **Reproducibilidad**: Registro completo de operaciones y resultados

## 🚀 Inicio Rápido

### Requisitos
- Python 3.9+
- pip o conda

### Instalación

```bash
git clone https://github.com/jaulda08/ai-scientific-agent.git
cd ai-scientific-agent
pip install -r requirements.txt
cp .env.example .env
# Edita .env con tus credenciales
```

### Uso Básico

```python
from src.core.agent import ScientificAgent
from src.skills.biology import BiologySkills

# Inicializar el agente
agent = ScientificAgent(
    model="gpt-4",
    skills=[BiologySkills()]
)

# Ejecutar una tarea científica
result = agent.run("Analiza la estructura proteica del PDB 1MBN")
print(result)
```

## 📁 Estructura del Proyecto

```
ai-scientific-agent/
├── src/
│   ├── __init__.py
│   ├── core/
│   │   ├── agent.py              # Agente principal
│   │   ├── memory.py             # Sistema de memoria
│   │   └── executor.py           # Executor de tareas
│   ├── skills/
│   │   ├── biology.py            # Habilidades de biología
│   │   ├── chemistry.py          # Habilidades de química
│   │   ├── physics.py            # Habilidades de física
│   │   ├── astronomy.py          # Habilidades de astronomía
│   │   └── base.py               # Clase base de habilidades
│   ├── databases/
│   │   ├── pubmed.py             # Integración PubMed
│   │   ├── uniprot.py            # Integración UniProt
│   │   ├── pdb.py                # Integración PDB
│   │   └── manager.py            # Gestor de bases de datos
│   ├── llm/
│   │   ├── openai_client.py      # Cliente OpenAI
│   │   ├── local_model.py        # Modelos locales
│   │   └── base.py               # Interfaz base
│   ├── api/
│   │   ├── main.py               # Aplicación FastAPI
│   │   ├── routes.py             # Rutas API
│   │   └── schemas.py            # Esquemas Pydantic
│   └── utils/
│       ├── logger.py             # Sistema de logging
│       ├── config.py             # Configuración
│       └── helpers.py            # Funciones auxiliares
├── tests/
│   ├── __init__.py
│   ├── test_agent.py
│   ├── test_skills.py
│   ├── test_databases.py
│   └── test_api.py
├── docs/
│   ├── ARCHITECTURE.md
│   ├── SKILLS.md
│   ├── DATABASE_INTEGRATION.md
│   └── API_REFERENCE.md
├── examples/
│   ├── basic_usage.py
│   ├── protein_analysis.py
│   ├── chemical_research.py
│   └── literature_review.py
├── .github/
│   └── workflows/
│       ├── tests.yml
│       └── deploy.yml
├── requirements.txt
├── .env.example
├── .gitignore
├── setup.py
├── pytest.ini
└── README.md
```

## 📚 Documentación

Para documentación detallada, consulta:
- [Arquitectura del Sistema](docs/ARCHITECTURE.md)
- [Habilidades Disponibles](docs/SKILLS.md)
- [Integración de Bases de Datos](docs/DATABASE_INTEGRATION.md)
- [Referencia de API](docs/API_REFERENCE.md)

## 🔬 Dominios Científicos Soportados

### Biología
- Análisis de proteínas
- Secuenciación de genomas
- Alineamiento de secuencias
- Análisis de vías metabólicas
- Bioinformática estructural

### Química
- Cálculos de propiedades moleculares
- Búsqueda de estructuras químicas
- Predicción de reactividad
- Análisis espectroscópico
- Modelado molecular

### Física
- Simulaciones de dinámica molecular
- Cálculos cuánticos
- Análisis de colisiones
- Termodinámica
- Mecánica estadística

### Astronomía
- Análisis de datos astronómicos
- Búsqueda de objetos celestes
- Modelado orbital
- Análisis espectrográfico
- Cosmología

## 🤝 Contribución

Contribuciones son bienvenidas! Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/amazing-feature`)
3. Commit tus cambios (`git commit -m 'Add amazing feature'`)
4. Push a la rama (`git push origin feature/amazing-feature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 👥 Autores

- **Tu Nombre** - Desarrollo inicial

## 🙏 Agradecimientos

- OpenAI por GPT-4
- Comunidad de código abierto científico
- Todos nuestros contribuidores

## 📞 Contacto

Para preguntas o sugerencias, abre un issue o contáctanos en [email].

---

**Empoderando la investigación científica con IA** 🚀🔬
