import argparse

def arg_pot():
    parser = argparse.ArgumentParser(description = "Selezione dei potenziali per la particella", usage = "python3 modulo_argparse.py --opzione")
    parser.add_argument("-v", "--opione1", action = "store", help = "Esempio di opzione con valore")
    
    return parser.parse_args

def main():
    args = arg_pot()

    if args.opzione1 != None:
        print("---------------------------------------------------------")
        print("potenziale scelto:", args.opzione1)
        print("---------------------------------------------------------")

