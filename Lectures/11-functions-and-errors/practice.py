def parse_amount(value: str) -> int:
    return int(value.strip())

for index, value in enumerate(['12','bad','0'], start=1):
    try:
        print(parse_amount(value))
    except ValueError:
        print('invalid row',index)
