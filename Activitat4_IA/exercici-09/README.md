# Exercici 9: la mida del model

**Objectiu:** comparar un model petit i un de més gran amb els mateixos prompts i la mateixa configuració.

**Predicció (abans de començar):** en què creieu que es notarà més la diferència entre el model petit i el gran?

**La vostra predicció:**

1. Descarregueu la versió d'1B paràmetres (la de 4B ja la teniu de la Preparació):

   ```
   ollama pull gemma3:1b
   ```

2. **Actualitzeu `lab.py`:** demaneu al model aquests dos canvis:
   - `--model`: el model que es fa servir (per defecte, `gemma3:4b`).
   - Després de cada resposta, imprimeix els **tokens per segon**: `eval_count / eval_duration * 1e9` (`eval_duration` és en nanosegons).

   *Pista:* després de cada resposta ha de sortir una línia nova amb els tokens per segon, calculada amb els camps `eval_count` i `eval_duration` de la resposta d'Ollama (que no mesuri el temps ell mateix).

3. **Comproveu-ho** amb aquesta ordre:

   ```powershell
   python lab.py "Hola" --vegades 1 --temperature 0 --num_predict 10 --model gemma3:1b
   ```

   Ha de mostrar els tokens generats, `prompt_eval_count` **i** els tokens per segon. Si en falta alguna cosa de les anteriors, demaneu-li al model que la recuperi.

4. Feu els quatre prompts a cada model, amb temperatura 0. Aquest bucle de PowerShell ho fa tot d'una vegada (8 execucions):

   ```powershell
   $prompts = @(
       "Quantes lletres «r» hi ha a la paraula «strawberry»?",
       "Quantes lletres «r» hi ha a la paraula «ferrocarril»?",
       "Escriu una frase en català sobre Barcelona.",
       "Quant fa 17 × 23? Explica-ho pas a pas."
   )
   foreach ($model in "gemma3:1b", "gemma3:4b") {
       foreach ($p in $prompts) {
           python lab.py $p --vegades 1 --temperature 0 --model $model
       }
   }
   ```

5. Anoteu a la taula la resposta i la velocitat (tokens per segon) de cada model. La velocitat depèn molt de l'ordinador: sense targeta gràfica serà bastant més baixa.

| Prompt | gemma3:1b | gemma3:4b |
| :- | :- | :- |
| Lletres «r» a «strawberry» (la resposta correcta és 3) | Diu 1 — Malament | Diu 2 - Malament |
| Lletres «r» a «ferrocarril» (la resposta correcta és 4) | Diu 2 - Malament | Diu 2 - Malament |
| Frase en català (s'entén? té errors?) | En lloc d'una frase, dona 4 frases amb errors  | S'entén bé i fa una sola frase |
| 17 × 23 (la resposta correcta és 391) | Encerta 391 pas a pas, però respon en italià | Encerta 391 pas a pas  |
| Ha respost en català? | No totes (3 en català, 1 en italià) | Sí  |
| Velocitat (tokens per segon) | 34,6 – 40,9 tokens/s | 13,2 – 14,3 tokens/s |

## Preguntes

1. Quines diferències de qualitat observeu entre els dos models?

   **Resposta: gemma3:4b segueix millor les instruccions, manté el català en totes les respostes i redacta explicacions més estructurades. gemma3:1b té més errors d'ortografia en català, canvia a l'italià en la multiplicació i no respecta el format d'una frase. Cap dels dos models ha encertat el recompte de lletres "r", però tots dos han calculat bé 17 × 23 = 391**

2. I de velocitat? Quin és l'equilibri entre mida, qualitat i recursos?

   **Resposta: gemma3:1b és gairebé tres vegades més ràpid que gemma3:4b i consumeix menys memòria. Un model petit convé quan es necessita molta velocitat o poc consum de recursos en tasques senzilles, mentre que un model més gran és preferible quan cal més precisió, seguiment d'instruccions o raonament més fi**

3. Per què creieu que comptar lletres és difícil per a un LLM? (Pista: el model veu tokens, no lletres.)

   **Resposta: Perquè els LLM no processen el text caràcter a caràcter, sinó que el divideixen en tokens. Això fa que una paraula no es llegeixi com una llista de lletres individuals i que el model hagi de deduir o reconstruir els caràcters del token, cosa que afavoreix errors en comptar lletres concretes.**

