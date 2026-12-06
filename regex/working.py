import re
import sys

def main():
    try:
        print(convert(input("Hours: ")))
    except ValueError:
        sys.exit("Formato Inválido")

def convert(hours):
    pattern = r'^([1-9]|1[0-2])(:[0-5][0-9])?\s?(AM|PM)? to ([1-9]|1[0-2])(:[0-5][0-9])?\s?(AM|PM)?$'
    match = re.match(pattern,hours)

    if not match:
        raise ValueError("Formato inválido")


    hora1 = transform(match.group(1),match.group(3))
    minuto1 = match.group(2) if match.group(2) else ":00"

    hora2 = transform(match.group(4),match.group(6) )
    minuto2 = match.group(5) if match.group(5) else ":00"

    return f"{hora1}{minuto1} to {hora2}{minuto2}"

def transform(hora, periodo):
    hora = int(hora)
    if periodo == "AM":
        if hora == 12:
            hora = 0
    elif periodo == "PM":
        if hora != 12:
            hora += 12
    return f"{hora:02}"


if __name__ == "__main__":
    main()
