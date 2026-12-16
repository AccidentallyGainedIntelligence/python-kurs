"""KAPITEL 13 · THEORIE 1 (Slim)

>>> erstelle_basis_arrays()["nullen_shape"]
(2, 3)
>>> erstelle_basis_arrays()["bereich"]
[0, 2, 4, 6, 8]
>>> erstelle_basis_arrays()["dimensionen"]
{'1d': 1, '2d': 2, '3d': 3}
"""


import numpy as np


def erstelle_basis_arrays() -> dict[str, object]:
    """Erstellt vier typische Basis-Arrays und gibt ihre Eckdaten zurück."""


    arr_1d = np.array([10, 20, 30])


    arr_2d = np.zeros((2, 3))


    arr_3d = np.ones((2, 2, 2))


    bereich = np.arange(0, 10, 2)


    return {
        "nullen_shape": arr_2d.shape,
        "bereich": bereich.tolist(),
        "dimensionen": {
            "1d": arr_1d.ndim,
            "2d": arr_2d.ndim,
            "3d": arr_3d.ndim,
        },
    }


if __name__ == "__main__":
    print("Basis-Arrays:", erstelle_basis_arrays())


    print("np.linspace(0, 1, 5):", np.linspace(0, 1, 5))
