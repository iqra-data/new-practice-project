from decimal import Decimal

def emissions(readings, factors):
    result = {}
    for site, kwh in readings:
        energy = Decimal(str(kwh))
        factor = Decimal(str(factors[site]))
        if not energy.is_finite() or not factor.is_finite() or min(energy,factor) < 0:
            raise ValueError("Invalid energy or factor")
        result[site] = result.get(site, Decimal(0)) + energy * factor
    return result

if __name__ == "__main__":
    print(emissions([("Plant A",100)], {"Plant A":"0.4"}))
