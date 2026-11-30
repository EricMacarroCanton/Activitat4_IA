import argparse
import sys
import ollama


def main():
    parser = argparse.ArgumentParser(description="Genera text amb Ollama.")
    parser.add_argument(
        "prompt",
        type=str,
        nargs="?",
        default=None,
        help="El prompt a generar (opcional si s'indica --fitxer).",
    )
    parser.add_argument(
        "--fitxer",
        type=str,
        default=None,
        help="Fitxer de text per fer servir com a prompt.",
    )
    parser.add_argument(
        "--model",
        type=str,
        default="gemma3:4b",
        help="Model d'Ollama a fer servir (per defecte: gemma3:4b).",
    )
    parser.add_argument(
        "--vegades",
        type=int,
        default=5,
        help="Nombre de vegades a generar el prompt (per defecte: 5).",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=1.0,
        help="Temperatura per la generació (per defecte: 1.0).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Llavor per reproduir resultats (per defecte: None).",
    )
    parser.add_argument(
        "--top_k",
        type=int,
        default=None,
        help="Nombre màxim de tokens candidats (per defecte: None).",
    )
    parser.add_argument(
        "--top_p",
        type=float,
        default=None,
        help="Probabilitat acumulada màxima dels tokens candidats (per defecte: None).",
    )
    parser.add_argument(
        "--num_predict",
        type=int,
        default=None,
        help="Nombre màxim de tokens a generar (per defecte: None).",
    )
    parser.add_argument(
        "--num_ctx",
        type=int,
        default=None,
        help="Mida del context (per defecte: None).",
    )

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)

    args = parser.parse_args()

    if args.fitxer is not None:
        with open(args.fitxer, "r", encoding="utf-8") as f:
            prompt_text = f.read()
    elif args.prompt is not None:
        prompt_text = args.prompt
    else:
        parser.error("Cal indicar un prompt o --fitxer.")

    print(f"Model: {args.model}")
    if args.fitxer is not None:
        print(f"Fitxer: {args.fitxer}")
    else:
        print(f"Prompt: {prompt_text}")
    print(f"vegades: {args.vegades}")
    print(f"temperature: {args.temperature}")
    if args.seed is not None:
        print(f"seed: {args.seed}")
    if args.top_k is not None:
        print(f"top_k: {args.top_k}")
    if args.top_p is not None:
        print(f"top_p: {args.top_p}")
    if args.num_predict is not None:
        print(f"num_predict: {args.num_predict}")
    if args.num_ctx is not None:
        print(f"num_ctx: {args.num_ctx}")
    print()

    for i in range(1, args.vegades + 1):
        options = {"temperature": args.temperature}
        if args.seed is not None:
            options["seed"] = args.seed
        if args.top_k is not None:
            options["top_k"] = args.top_k
        if args.top_p is not None:
            options["top_p"] = args.top_p
        if args.num_predict is not None:
            options["num_predict"] = args.num_predict
        if args.num_ctx is not None:
            options["num_ctx"] = args.num_ctx

        response = ollama.generate(
            model=args.model,
            prompt=prompt_text,
            options=options,
        )
        eval_count = response.get("eval_count")
        eval_duration = response.get("eval_duration")
        prompt_eval_count = response.get("prompt_eval_count")

        print(f"{i}. {response['response'].strip()}")
        print(
            f"   prompt_eval_count: {prompt_eval_count} | "
            f"tokens generats (eval_count): {eval_count}"
        )
        if eval_count is not None and eval_duration:
            tok_per_sec = eval_count / eval_duration * 1e9
            print(f"   tokens/s: {tok_per_sec:.2f}")


if __name__ == "__main__":
    main()