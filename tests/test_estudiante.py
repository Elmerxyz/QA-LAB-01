from src.estudiante import evaluar_nota

def test_estudiante_aprobado():
    nota = 15
    resultado_esperado = "aprobado"
    resultado_real = evaluar_nota(nota)
    
    assert resultado_real == resultado_esperado

def test_estudiante_desaprobado():
    nota = 8
    resultado_esperado = "desaprobado"
    
    resultado_real = evaluar_nota(nota)
    
    assert resultado_real == resultado_esperado

def test_estudiante_limite():
    nota = 11
    resultado_esperado = "aprobado"
    
    resultado_real = evaluar_nota(nota)
    
    assert resultado_real == resultado_esperado