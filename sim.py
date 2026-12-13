
# Dados do teste: prioridade maior = mais importante
TAREFAS = {
    'L': {'prio': 1, 'chegada': 0, 'ops': ['lock', 'c', 'c', 'c', 'c', 'unlock', 'c', 'c']},
    'M': {'prio': 2, 'chegada': 3, 'ops': ['c'] * 8},
    'H': {'prio': 3, 'chegada': 2, 'ops': ['lock', 'c', 'c', 'unlock', 'c']},
}


def simular(herda):
    # Estado de cada tarefa (como um PCB): contador de programa e término
    T = {n: dict(t, pc=0, fim=None, lock_em=None) for n, t in TAREFAS.items()}
    dono = None          # quem segura o lock (como o campo owner do mutex)
    tempo = 0
    linha = ''           # linha do tempo: qual tarefa rodou em cada tick

    def proxima_op(n):
        return T[n]['ops'][T[n]['pc']]

    while any(t['fim'] is None for t in T.values()):
        # Tarefas que já chegaram e ainda não terminaram
        prontas = [n for n, t in T.items() if t['chegada'] <= tempo and t['fim'] is None]

        def prio_efetiva(n):
            p = T[n]['prio']
            # Herança: o dono do lock assume a maior prioridade entre os que esperam
            if herda and dono == n:
                p = max([p] + [T[m]['prio'] for m in prontas
                               if m != n and proxima_op(m) == 'lock'])
            return p

        # Quem quer o lock e ele está ocupado por outro fica bloqueado
        candidatas = [n for n in prontas
                      if not (proxima_op(n) == 'lock' and dono not in (None, n))]
        if not candidatas:
            tempo += 1
            linha += '.'
            continue

        n = max(candidatas, key=prio_efetiva)   # escalonador por prioridade
        t, op = T[n], proxima_op(n)
        if op == 'lock':
            dono = n
            t['lock_em'] = tempo
            t['pc'] += 1
        elif op == 'unlock':
            dono = None
            t['pc'] += 1
        else:                                    # 'c': usa 1 tick de CPU
            t['pc'] += 1
            tempo += 1
            linha += n
        if t['pc'] == len(t['ops']) and t['fim'] is None:
            t['fim'] = tempo

    bloqueio_H = T['H']['lock_em'] - T['H']['chegada']
    return linha, {n: t['fim'] for n, t in T.items()}, bloqueio_H


for herda in (False, True):
    linha, fim, bloqueio = simular(herda)
    print(f"Herança de prioridade: {'SIM' if herda else 'NÃO'}")
    print("  Linha do tempo :", linha)
    print("  Término        :", fim)
    print("  Bloqueio de H  :", bloqueio, "ticks")
    print()