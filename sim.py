"""
Simulação com M aleatória: duração e chegada de M variam a cada execução.

"""

import random
import sys


def simular(tarefas, herda):
    """Mesma lógica do sim.py, mas recebendo as tarefas como parâmetro."""
    T = {n: dict(t, pc=0, fim=None, lock_em=None) for n, t in tarefas.items()}
    dono = None
    tempo = 0
    linha = ''

    def proxima_op(n):
        return T[n]['ops'][T[n]['pc']]

    while any(t['fim'] is None for t in T.values()):
        prontas = [n for n, t in T.items() if t['chegada'] <= tempo and t['fim'] is None]

        def prio_efetiva(n):
            p = T[n]['prio']
            if herda and dono == n:
                p = max([p] + [T[m]['prio'] for m in prontas
                               if m != n and proxima_op(m) == 'lock'])
            return p

        candidatas = [n for n in prontas
                      if not (proxima_op(n) == 'lock' and dono not in (None, n))]
        if not candidatas:
            tempo += 1
            linha += '.'
            continue

        n = max(candidatas, key=prio_efetiva)
        t, op = T[n], proxima_op(n)
        if op == 'lock':
            dono = n
            t['lock_em'] = tempo
            t['pc'] += 1
        elif op == 'unlock':
            dono = None
            t['pc'] += 1
        else:
            t['pc'] += 1
            tempo += 1
            linha += n
        if t['pc'] == len(t['ops']) and t['fim'] is None:
            t['fim'] = tempo

    bloqueio_H = T['H']['lock_em'] - T['H']['chegada']
    return linha, {n: t['fim'] for n, t in T.items()}, bloqueio_H


def sortear_tarefas(rng):
    """L e H são fixas. M tem chegada e duração sorteadas."""
    chegada_M = rng.randint(0, 8)      # t em que M chega
    duracao_M = rng.randint(2, 20)     # ticks de CPU de M
    return {
        'L': {'prio': 1, 'chegada': 0, 'ops': ['lock'] + ['c'] * 4 + ['unlock'] + ['c'] * 2},
        'M': {'prio': 2, 'chegada': chegada_M, 'ops': ['c'] * duracao_M},
        'H': {'prio': 3, 'chegada': 2, 'ops': ['lock', 'c', 'c', 'unlock', 'c']},
    }, chegada_M, duracao_M


if __name__ == '__main__':
    semente = int(sys.argv[1]) if len(sys.argv) > 1 else 42
    rodadas = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
    rng = random.Random(semente)   # mesma semente = mesmos sorteios

    print(f"Semente={semente}  Rodadas={rodadas}\n")
    print("Primeiras 5 rodadas:")
    print(f"{'M chega':>8} {'M dura':>7} | {'bloqueio H sem':>14} {'com':>4} | {'término H sem':>13} {'com':>4}")

    blq_sem, blq_com, fim_sem, fim_com, com_inversao = [], [], [], [], 0
    for i in range(rodadas):
        tarefas, chegada_M, duracao_M = sortear_tarefas(rng)
        _, fim_s, b_s = simular(tarefas, herda=False)
        _, fim_c, b_c = simular(tarefas, herda=True)
        blq_sem.append(b_s); blq_com.append(b_c)
        fim_sem.append(fim_s['H']); fim_com.append(fim_c['H'])
        if b_s > b_c:
            com_inversao += 1
        if i < 5:
            print(f"{chegada_M:>8} {duracao_M:>7} | {b_s:>14} {b_c:>4} | {fim_s['H']:>13} {fim_c['H']:>4}")

    media = lambda v: sum(v) / len(v)
    print("\nResumo:")
    print(f"  Rodadas em que a herança reduziu o bloqueio de H: {com_inversao} de {rodadas} "
          f"({100 * com_inversao / rodadas:.1f}%)")
    print(f"  Bloqueio de H  - média: sem={media(blq_sem):.1f}  com={media(blq_com):.1f} ticks"
          f" | máximo: sem={max(blq_sem)}  com={max(blq_com)}")
    print(f"  Término de H   - média: sem={media(fim_sem):.1f}  com={media(fim_com):.1f}"
          f" | máximo: sem={max(fim_sem)}  com={max(fim_com)}")