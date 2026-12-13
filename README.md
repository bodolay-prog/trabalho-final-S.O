# Trabalho Final de S.O sobre Inversão de Prioridade e Herança de Prioridade
Componentes de equipe:
- Cauã Bodolay
- Brenno Siqueira
- Pedro Felipe
- Matheus Rodrigues

## Sobre o trabalho
 
Simulação em tempo discreto de uma **inversão de prioridade**, o problema que causou os reinícios da sonda Mars Pathfinder em 1997, e de sua solução, a **herança de prioridade**.
 
Tópicos da disciplina que fundamentam o tema:
- **Gerenciamento de Processos:** escalonamento preemptivo por prioridade.
- **Impasses:** exclusão mútua, locks e espera por recurso.

 
## Como executar
 
Requisito: Python 3.8 ou superior. Não há bibliotecas externas.
 
```bash
python sim.py
```

## Limitações
 
É um modelo simplificado: não usa threads reais, não há interrupções e a preempção só ocorre entre operações. A herança de prioridade resolve a inversão de prioridade, mas não resolve deadlock.
 
## Declaração de uso de IA
 
_(preencher: ferramentas usadas, etapas e como a equipe revisou o resultado)_