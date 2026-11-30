# Exercici 1: la temperatura

**Objectiu:** veure que amb temperatura 0 el model és previsible (però no per això encerta), que a mesura que puja les respostes es fan més variades i que la temperatura no canvia res quan la pregunta només té una resposta correcta.

**Predicció (abans de començar):** què creieu que passarà amb les respostes quan pugeu la temperatura?

**La vostra predicció:** Crec que, quan augmenti la temperatura, les respostes del model seran més variades i menys previsibles. Amb temperatura 0, probablement sempre respondrà el mateix, mentre que amb temperatures més altes podrà donar respostes diferents.

## Primera prova: una paraula

1. Inicieu el model i fixeu la temperatura a 0:

       ollama run gemma3:4b
       >>> /set parameter temperature 0

2. Escriviu aquest prompt, llegiu la resposta, anoteu-la a la **taula 1** i feu `/clear`. Repetiu-ho fins a tenir **3 respostes** (una a cada columna):

       Digues una paraula en català de més de 10 lletres. Respon només amb la paraula.

3. Repetiu el pas 2 amb `/set parameter temperature 0.8` i, després, amb `/set parameter temperature 1.5`. Cada temperatura és una fila de la taula.

**Taula 1: la paraula**

| Temperatura | Resposta 1 | Resposta 2 | Resposta 3 |
| :- | :- | :- | :- |
| 0 | Explicitud | Il·lustració | Estratègia |
| 0.8 | Inconvenient | Estratègia | Estratègia |
| 1.5 | Estructuralisme | Inconvençent | Observació |

## Segona prova: una pregunta amb una sola resposta

4. Feu el mateix que a la primera prova (3 respostes per temperatura, amb `/clear` entre cadascuna), però només amb les temperatures 0 i 1.5 i amb aquest altre prompt. Comenceu per la temperatura 0: torneu-la a fixar amb `/set parameter temperature 0`, perquè ara la teniu a 1.5. Anoteu les respostes a la **taula 2**, encara que sembli que sempre sortirà el mateix: és justament el que voleu comprovar:

       Quina és la capital de França? Respon només amb el nom.

**Taula 2: la capital de França**

| Temperatura | Resposta 1 | Resposta 2 | Resposta 3 |
| :- | :- | :- | :- |
| 0 | París | París | París |
| 1.5 | París | París | París |

## Preguntes

1. Mireu la taula 1. Les tres respostes amb temperatura 0 són iguals? Per què? Compteu les lletres de la paraula: en té més de 10? Que sempre surti la mateixa paraula vol dir que sigui correcta?

   **Resposta:** No, les tres respostes amb temperatura 0 no són iguals. Han sortit «Explicitud», «Il·lustració» i «Estratègia». Encara que la temperatura 0 fa que el model triï el token més probable, en aquest cas ha variat entre aquestes opcions. Pel que fa a les lletres, només «Il·lustració» amb 11 lletres té més de 10. "Explicitud" que en té 10 i "Estratègia" amb les mateixies i no superen les 10 lletres. Això demostra que encara que una resposta es repeteixi, no vol dir que compleixi el requisit ni que sigui correcta.

2. Què passa quan pugeu la temperatura? Surten paraules diferents? N'hi ha alguna que no tingui més de 10 lletres o que no sembli una paraula real?

   **Resposta:** Quan pugem la temperatura les respostes són més variades i surten paraules diferents, però també augmenta el risc d'errors. Hi ha paraules que no tenen més de 10 lletres com "Estratègia" o "Observació"  ambdues amb 10 lletres. A temperatura 1.5, fins i tot apareix "Inconvençent" que no és una paraula acceptada en català).

3. Mireu la taula 2. Les respostes sobre la capital canvien tant com les de la paraula quan puja la temperatura? Per què creieu que la temperatura hi té tan poc efecte? (Pista: quantes respostes correctes té cada pregunta? La temperatura només dona varietat quan el model dubta entre diverses opcions.)

   **Resposta:** No, les respostes sobre la capital de França no canvien, en totes les proves respon "París". Això passa perquè és una pregunta amb una única resposta correcta, de manera que la probabilitat de "París" és tan alta respecte a qualsevol altra opció que l'augment de temperatura no la fa variar.

4. Amb les vostres paraules: què fa el paràmetre `temperature`?

   **Resposta:** El paràmetre `temperature` controla la aleatorietat i la varietat a l'hora de triar el següent token. Amb una temperatura baixa el model és més conservador i previsible i amb una temperatura alta, dona més probabilitat a opcions menys probables, fet que afegeix varietat però també pot generar errors o paraules inventades.
