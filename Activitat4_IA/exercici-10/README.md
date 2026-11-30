# Exercici 10: sortida estructurada en JSON

**Objectiu:** obtenir respostes que un programa pugui llegir. Quan un LLM forma part d'una aplicació, la resposta sovint ha de ser JSON vàlid, no text lliure.

**Predicció (abans de començar):** si demaneu al model que respongui en JSON, la resposta es podrà llegir directament amb `json.loads`?

**La vostra predicció:**

Aquest exercici no necessita `lab.py`: feu servir directament l'ordre `ollama run`.

1. Deseu aquest prompt en una variable de PowerShell:

   ```powershell
   $prompt = "Extreu les dades d'aquesta línia de registre: «ERROR 2026-11-20 14:32 al servidor db-02: connexió rebutjada al port 5432.» Respon en JSON amb les claus nivell, data, hora, servidor i port."
   ```

2. Executeu-lo primer sense `--format` i després amb `--format json` (que demana a Ollama que la resposta sigui JSON), i compareu les dues respostes. Fixeu-vos en la primera i l'última línia de cada una:

   ```powershell
   ollama run gemma3:4b $prompt
   ollama run gemma3:4b --format json $prompt
   ```

3. Repetiu les dues ordres 3 vegades. La temperatura per defecte és 1, així que cada resposta pot ser diferent. La resposta amb `--format json` continua sent JSON pur cada vegada?
4. Mireu el valor del camp `port` a les respostes: és un número o un text?

## Preguntes

1. Per què fallaria `json.loads` amb la primera resposta (la de sense `--format`), si el contingut sembla correcte?

   **Resposta: Perquè sense --format json el model afegeix els delimitadors (```json a la primera línia i ``` a l'última línia). json.loads espera un JSON pur i quan troba aquestes marques llança un error de parsejat tot i que l'objecte estigui ben formatat.**

2. Què fa `--format json`? Garanteix que les dades siguin correctes o només que el format sigui vàlid? (Penseu en el camp `port`.)

   **Resposta: --format json força que la sortida compleixi la sintaxi de JSON vàlid però no garanteix que les dades o els tipus siguin correctes. En les proves, port surt sempre com a cadena de text i no com a enter, i tampoc s'assegura que el model no s'equivoqui al extreure un camp o al inventar-se un valor**

3. En quin tipus d'aplicació necessitaríeu que el model respongués sempre en JSON?

   **Resposta: En qualsevol aplicació on un programa hagi de llegir i fer servir les dades automàticament sense que una persona les copiï a mà: per exemple, per llegir logs o errors o extreure dades d'un formulari o factura**

