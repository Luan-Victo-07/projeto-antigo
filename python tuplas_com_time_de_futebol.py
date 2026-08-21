print(' VEJA E PROCURE O SEU TIME DE FOOTBOL')
print("-=-"*10)
c = (
    'Flamengo', 'Palmeiras', 'Cruzeiro', 'Mirassol',
    'Fluminense', 'Botafogo', 'Bahia', 'São Paulo',
    'Grêmio', 'RB Bragantino', 'Atlético-MG', 'Santos',
    'Corinthians', 'Vasco', 'Vitória', 'Internacional',
    'Ceará', 'Fortaleza', 'Juventude', 'Sport'
)
print(f' lista de times {c}')
print(f' os cinco primeiros são {c[0:5]}')
print(f' os quatro ultimos são {c[16:20]}')
print(f'times em ordens{sorted(c)}')
print(f' o time do mirassol {c.index("Mirassol")+1}ªposição')
