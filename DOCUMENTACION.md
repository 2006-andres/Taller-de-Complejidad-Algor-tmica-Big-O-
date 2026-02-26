La versión que utiliza un set es más rápida porque reduce la cantidad de comparaciones necesarias. 
En la implementación ingenua se usan dos bucles anidados, lo que provoca una complejidad O(n²).

En cambio, los set en Python permiten buscar elementos en tiempo constante O(1) gracias al uso de tablas hash. 
Al recorrer la lista solo una vez y verificar la pertenencia en un set, la complejidad total del algoritmo pasa a ser O(n).

Por eso, la versión con set es más eficiente, especialmente cuando las listas son grandes.