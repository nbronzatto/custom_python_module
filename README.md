**Nota:** Este exemplo foi usado para criar um modulo customizado para utilizar no Microsoft Fabric.

# Estrutura Base

Breve exemplo de como contruir um módulo customizado e utilizável no python.

```
custom_python_module/
│
├── pyproject.toml          obrigatório
├── README.md               (opcional)
│
├── src/                    recomendado (evita bugs de import)
│   └── nat_shared_utils/   nome do pacote importável
│       ├── __init__.py
│       ├── math_utils.py
│       ├── print_teste.py
│       ├── dates_times.py
│       └── string_utils.py
│
└── tests/                  (opcional)
```

# 1.`pyproject.toml` (essencial)

```toml
# Define COMO o pacote é construído
[build-system]
requires = ["setuptools>=61.0", "wheel"]
build-backend = "setuptools.build_meta"

# Metadados do pacote
[project]
name = "nat_utils"
version = "0.0.1"
description = "Utilitários Python compartilhados"
readme = "README.md"
requires-python = ">=3.9"

# Informações do autor
authors = [
  { name="Nack", email="emailcontato@email.com.br" }
]

dependencies = []
```

Sem isso, **`python -m build` não funciona**.

# 2.Código do pacote (`src/nat_shared_utils/`)

### `math_utils.py`

```python
def soma(a: float, b: float) -> float:
    return a + b

def subtracao(a: float, b: float) -> float:
    return a - b

def media(valores: list[float]) -> float:
    if not valores:
        raise ValueError("Lista vazia")
    return sum(valores) / len(valores)
```

### `string_utils.py`

```python
def para_maiusculo(texto: str) -> str:
    return texto.upper()

def para_minusculo(texto: str) -> str:
    return texto.lower()
```

### `print_teste.py`

```python
def funcionou(n: int) -> str:
    print("Modulo criado, importado !")
    for i in range(n):
        print(f"Funcionou {i} vezes ...")
```

### `dates_times.py`

```python
from datetime import datetime, timedelta

def hora() -> str:
    """Retorna a hora atual no formato HH:MM:SS"""
    return datetime.now().strftime("%H:%M:%S")
```

### `__init__.py` (interface pública)

```python
from .math_utils import soma, subtracao, media
from .string_utils import para_maiusculo, para_minusculo
from .dates_times import hora
from .print_teste import funcionou

__all__ = [
    "hora",
    "soma",
    "subtracao",
    "media",
    "para_maiusculo",
    "para_minusculo",
    "funcionou"
]
```

Para referenciar da seguinte forma:

```python
import nat_shared_utils
nat_shared_utils.soma(1, 2)
```

# 3.Build do pacote

Na **raiz do projeto**:

```bash
python -m build
```

Resultado:

```
dist/
├── nat_utils-0.0.1-py3-none-any.whl # pacote pronto para instalação rápida via pip
└── nat_utils-0.0.1.tar.gz      # código-fonte do pacote para build/instalação local

```

# 4.Instalação

```bash
pip install dist/nat_utils-0.0.1-py3-none-any.whl
```

```python
from nat_utils import media
print(media([1, 2, 3]))
```

# 5.Documentação oficial

| Link | O que é | Para que usar |
| --- | --- | --- |
| https://packaging.python.org/guides/writing-pyproject-toml/ | **Python Packaging User Guide – pyproject.toml** | Guia oficial explicando **como escrever e estruturar** o `pyproject.toml` (campos `[build-system]`, `[project]`, dependências, versão, etc.) |
| https://packaging.python.org/pt-br/latest/guides/writing-pyproject-toml/ | **Guia oficial em português** | Mesma documentação acima, **traduzida**, útil para consulta rápida e onboarding |
| https://packaging.python.org/tutorials/packaging-projects/ | **Tutorial oficial de empacotamento** | Passo-a-passo completo: estrutura de pastas, build, geração de wheel e instalação com pip |
| https://pip.pypa.io/en/stable/reference/build-system/pyproject-toml/ | **Documentação do pip sobre pyproject.toml** | Explica **como o pip lê e usa** o `pyproject.toml` durante instalação e build |
| https://setuptools.pypa.io/en/latest/userguide/pyproject_config.html | **Setuptools + pyproject.toml** | Referência oficial de **como configurar setuptools** como build backend usando `pyproject.toml` |
| https://setuptools.pypa.io/en/latest/userguide/index.html | **Guia geral do setuptools** | Documentação completa do setuptools (build, distribuição, versionamento) |
| https://build.pypa.io/ | **Ferramenta `build` (PyPA)** | Documentação do comando `python -m build` que gera `.whl` e `.tar.gz` |
| https://peps.python.org/pep-0517/ | **PEP 517** | Define o **padrão de build backend** (como setuptools, poetry, etc.) |
| https://peps.python.org/pep-0518/ | **PEP 518** | Define **como declarar dependências de build** no `pyproject.toml` |
| https://peps.python.org/pep-0621/ | **PEP 621** | Define o **formato oficial dos metadados** do projeto em `[project]` |
| https://peps.python.org/pep-0660/ | **PEP 660** | Define **instalação em modo editável** (`pip install -e`) no padrão moderno |
