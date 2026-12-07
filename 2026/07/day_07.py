from fractions import Fraction


class Objects:
    # Ogni riga è un'equazione lineare, risolta per x e y insieme con l'eliminazione
    # di Gauss-Jordan: alcune etichette si trovano solo combinando più equazioni
    # (per esempio quelle definite due volte), cosa che la sola propagazione non fa.
    def __init__(self, data):
        # etichetta pivot -> (altre etichette con i loro coefficienti, x, y), cioè
        # pivot + somma(coefficiente * altra) = (x, y)
        self.pivots = {}
        for line in data.strip().splitlines():
            label, position = line.split(' is ')
            if position[:3] == 'at ':
                x, y = position[3:].split(',')
                self.add_equation({label: 1}, int(x), int(y))
            elif 'between ' in position:
                first, second = position.split('between ')[1].split(' and ')
                coefficients = {label: 2}
                for other in (first, second):
                    coefficients[other] = coefficients.get(other, 0) - 1
                self.add_equation(coefficients, 0, 0)
            else:
                assert ' from ' in position
                coords, other = position.split(' from ')
                x, y = coords.split(',')
                self.add_equation({label: 1, other: -1}, int(x), int(y))
        # Etichette determinate: nella loro equazione non resta nessuna etichetta libera
        self.objects = {label: (x, y) for label, (others, x, y) in self.pivots.items() if not others}

    def add_equation(self, coefficients, x, y):
        coefficients = {label: Fraction(c) for label, c in coefficients.items() if c}
        x, y = Fraction(x), Fraction(y)
        # Sostituisce le etichette che sono già pivot con le loro equazioni
        for label in [label for label in coefficients if label in self.pivots]:
            factor = coefficients.pop(label)
            others, pivot_x, pivot_y = self.pivots[label]
            for other, c in others.items():
                coefficients[other] = coefficients.get(other, 0) - factor * c
            x, y = x - factor * pivot_x, y - factor * pivot_y
        coefficients = {label: c for label, c in coefficients.items() if c}
        if not coefficients:
            raise Exception("Impossibile")
        pivot = min(coefficients)
        factor = coefficients.pop(pivot)
        coefficients = {label: c / factor for label, c in coefficients.items()}
        x, y = x / factor, y / factor
        # Toglie il nuovo pivot dalle equazioni esistenti
        for label, (others, pivot_x, pivot_y) in self.pivots.items():
            if pivot in others:
                factor = others.pop(pivot)
                for other, c in coefficients.items():
                    others[other] = others.get(other, 0) - factor * c
                    if not others[other]:
                        del others[other]
                self.pivots[label] = (others, pivot_x - factor * x, pivot_y - factor * y)
        self.pivots[pivot] = (coefficients, x, y)

    @property
    def shovel(self):
        return f"{','.join(str(n) for n in self.objects['SHOVEL'])}"

    @property
    def x(self):
        return f"{','.join(str(n) for n in self.objects['X'])}"


def solve1(data: str) -> str:
    return Objects(data).shovel

def solve2(data: str) -> str:
    return Objects(data).x


if __name__ == "__main__":
    import os, sys  # noqa: E401
    data = open((sys.argv + [os.path.dirname(__file__) + "/input.txt"])[1]).read()
    print(solve1(data))
    print(solve2(data))
