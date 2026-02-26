Análisis: La variable i comienza en 1 y en cada iteración se multiplica por 2:

Valores de ejemplo:1 → 2 → 4 → 8 → 16 → 32 → ... → n

Esto significa que el crecimiento es exponencial, pero el número de iteraciones es logarítmico.

El ciclo termina cuando:2k≥n

Aplicando logaritmo: K=log2(𝑛)
-------------------------------------------------------------------------------------------------------
MEJOR CASO

Cuando 𝑛=1, el ciclo no se ejecuta.

Complejidad:O(1)

-------------------------------------------------------------------------------------------------------
PEOR CASO
Cuando 𝑛 es grande.

Número de iteraciones: log(n)

Complejidad: O(log n)
 
-------------------------------------------------------------------------------------------------------
CONCLUSION

El algoritmo tiene crecimiento logarítmico porque en cada paso reduce el problema a la mitad.

Complejidad general: O(log n)

-------------------------------------------------------------------------------------------------------