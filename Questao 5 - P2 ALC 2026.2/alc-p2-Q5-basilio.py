# -*- coding: utf-8 -*-
# P2 de Algebra Linear Computacional, QUESTAO 5.
# imagem_espelhada(v, a, b): imagem de v num espelho que e o plano
# gerado por a e b (plano que passa pela origem).
#
# Ideia: o espelho deixa parado o que esta NO plano e inverte o que esta
# FORA dele. Separando v em duas partes,
#     v = p + r,   p = projecao de v no plano,   r = v - p (perpendicular),
# a imagem fica  v' = p - r = p - (v - p) = 2p - v.
# Para projetar, monto uma base ortonormal {q1, q2} do plano por
# Gram-Schmidt; ai  p = (q1 . v) q1 + (q2 . v) q2.
import numpy as np


def imagem_espelhada(v, a, b):
    # v: vetor a ser espelhado; a, b: vetores que geram o plano do espelho.
    # Os tres sao vetores coluna de n dimensoes (aceita tambem lista ou
    # vetor "deitado"). A resposta sai no MESMO formato do v recebido.
    v = np.asarray(v, dtype=float)
    formato = v.shape
    v = v.reshape(-1)
    a = np.asarray(a, dtype=float).reshape(-1)
    b = np.asarray(b, dtype=float).reshape(-1)
    if not (v.size == a.size == b.size):
        raise ValueError("Os tres vetores precisam ter a mesma dimensao n.")

    # Gram-Schmidt: base ortonormal do plano gerado por a e b.
    # Vetor menor que 'tol' conta como zero (erro de arredondamento);
    # assim a funcao nao quebra se a e b forem paralelos ou nulos.
    escala = max(np.linalg.norm(v), np.linalg.norm(a), np.linalg.norm(b), 1.0)
    tol = 1e-12 * escala
    base = []
    for w in (a, b):
        u = w.copy()
        for _ in range(2):                   # 2 passadas: mais precisao
            for q in base:
                u = u - np.dot(q, u) * q     # tira a parte que ja esta na base
        norma = np.linalg.norm(u)
        if norma > tol:
            base.append(u / norma)           # normaliza (comprimento 1)

    # p = projecao de v no plano
    p = np.zeros_like(v)
    for q in base:
        p = p + np.dot(q, v) * q

    v_linha = 2.0 * p - v                    # imagem espelhada
    return v_linha.reshape(formato)


if __name__ == "__main__":
    # Exemplo 3D: espelho = plano xy (gerado por e1 e e2).
    v = np.array([[1.0], [2.0], [3.0]])
    a = np.array([[1.0], [0.0], [0.0]])
    b = np.array([[0.0], [1.0], [0.0]])
    print("v' =")
    print(imagem_espelhada(v, a, b))         # esperado: [1, 2, -3]
