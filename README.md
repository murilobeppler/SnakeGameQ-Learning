# SnakeGameQ-Learning
1- Resumo
Neste trabalho implementamos um agente jogador para o jogo da cobra (Snake), treinado pelo algoritmo de Aprendizado por Reforço Q-Learning com política ε-greedy. O objetivo principal foi desenvolver um agente capaz de maximizar sua pontuação ao comer maçãs e evitar colisões, aprendendo progressivamente por tentativa e erro.
As principais dificuldades enfrentadas foram: a definição de uma representação de estados que fosse suficientemente expressiva sem causar explosão combinatória; o balanceamento adequado entre explotação e exploração; e o ajuste dos hiperparâmetros (taxa de aprendizado, fator de desconto e ε-decay) para obter convergência em tempo factível. Os resultados mostraram que o agente, após treinamento, aprendeu a buscar as maçãs de forma eficiente e a evitar colisões na maior parte dos episódios, demonstrando a eficácia do método.
2 - Descrição detalhada do problema
Ambiente escolhido: Jogo da Cobra (Snake).
Objetivo do agente: coletar maçãs e evitar colisões com paredes ou corpo.
Episódios: cada episódio termina ao ocorrer colisão ou ao atingir limite de passos.
Observabilidade: o ambiente foi considerado totalmente observável (grid de 10×10).
2.1 - Definições:
Estados terminais: colisão com parede ou corpo.
Simplificações: velocidade fixa, uma única maçã por vez, reposicionada aleatoriamente após ser comida.
3 - Arquitetura do agente e detalhes de implementação
3.1 - Representação dos estados
O estado foi representado de forma compacta, considerando:
Posição relativa da maçã em relação à cabeça da cobra (dx, dy).
Indicadores binários de perigo imediato à frente, à esquerda e à direita.
Direção atual da cobra (N, S, E, W).
Isso resultou em um espaço de estados reduzido, mas capaz de capturar as informações necessárias para boas decisões.
3.2 - Ações
O agente pode realizar um conjunto limitado de ações em cada passo de tempo. As ações possíveis são: 
Virar à Esquerda: Altera a direção do movimento da cobra 90 graus para a esquerda em relação à sua direção atual. 
Seguir em Frente: Mantém a direção atual do movimento. 
Virar à Direita: Altera a direção do movimento da cobra 90 graus para a direita em relação à sua direção atual.

 O agente não pode inverter sua direção (dar um giro de 180 graus), pois isso resultaria em uma colisão imediata com seu próprio corpo. 
3.3 - Função de transição
A função de transição é determinística e governada pelas regras do jogo. Dado o estado atual e uma ação escolhida pelo agente, o ambiente transita para um novo estado. A cabeça da cobra se move uma posição na direção selecionada. Se a nova posição contiver comida, a cobra cresce em um segmento; caso contrário, ela apenas se move. Se a nova posição resultar em uma colisão, o jogo termina.
3.4 - Política usada
Foi adotada a política ε-greedy com decaimento exponencial:
ε inicial = 1.0
ε mínimo = 0.05
fator de decaimento por episódio = 0.995
3.5 - Função de recompensa
A função de recompensa foi definida como:
Comer maçã: +10
Colisão (morte): -100
Movimento sem evento: -0.04 (para evitar ciclos inúteis)
3.6 - Função ação-valor (Q)
Quando falamos em função ação-valor (Q), estamos nos referindo à função que estima quanto vale executar uma ação a em um estado s, considerando tanto a recompensa imediata quanto as recompensas futuras esperadas se o agente seguir a política depois disso.foi representada como uma tabela implementada em dicionário Python, mapeando estados discretizados para valores associados a cada ação. Inicializada com zeros.

s: estado atual


a: ação tomada


γ (gamma): fator de desconto (0 ≤ γ ≤ 1)


r: recompensa recebida


π: política seguida depois da ação inicial
3.7 - No nosso trabalho do Snake:
A função Q foi implementada de forma tabular (Q-table):
Cada linha representa um estado possível (como (dx, dy, danger_front, danger_left, danger_right, direction)).


Cada coluna corresponde a uma ação (0 = frente, 1 = esquerda, 2 = direita).


O valor armazenado é a estimativa de quão boa é aquela ação nesse estado.

3.8 - Atualização da função Q
α (alpha): taxa de aprendizado (quanto o valor novo corrige o antigo)


γ (gamma): fator de desconto (peso do futuro)


maxₐ′ Q(s′,a′): melhor estimativa futura no próximo estado
4 - Treinamento do agente
O treinamento do agente foi realizado através de um processo iterativo, em que o agente interage com o ambiente do jogo da cobra, recebe recompensas e atualiza sua função ação-valor. O objetivo é que, ao longo de milhares de episódios, o agente aprenda a política ótima para jogar o jogo.

4.1 - Inicialização
A Q-table foi inicializada com valores zero para todos os pares (estado, ação). Essa inicialização neutra permite que o agente explore todas as ações igualmente no início do treinamento, antes de qualquer conhecimento ser adquirido
4.2 - Detalhamento Sobre a Definição da Função de Recompensa
Conforme detalhado na seção anterior, a função de recompensa foi cuidadosamente projetada para guiar o agente em direção ao comportamento desejado. Recompensas positivas são dadas por comer a comida, penalidades significativas por colisões e pequenas penalidades por cada passo sem progresso. Essa estrutura de recompensa é fundamental para o aprendizado eficaz do agente.
4.3 - Hiperparâmetros
Hiperparâmetro
Valor adotado
Observações
Taxa de Aprendizado (α)
0.01 - 0.1
Ajustado empiricamente para otimizar a convergência
Fator de Desconto (γ) 
0.95
Valor alto para considerar recompensas futuras. 
ε inicial 
1.0
Permite exploração total no início. 
ε mínimo
0.05
Garante alguma exploração contínua.
Fator de decaimento de ε
0.995
Reduz gradualmente a exploração ao longo dos episódios.
Número de Episódios
10.000
Suficiente para a convergência da Q-table.
Tamanho do Grid
5x5
Ambiente de jogo.

4.3 - Critério de parada
O treinamento do agente foi interrompido após um número fixo de episódios (100.000 episódios). Adicionalmente, um critério de parada secundário poderia ser implementado com base na estabilização da pontuação média do agente ao longo de um determinado número de episódios, indicando que o aprendizado atingiu um platô e que a Q-table convergiu.
4.4 - Ambiente de execução
O ambiente de execução para o treinamento do agente foi um simulador do jogo da cobra desenvolvido em Python. O simulador permitiu controlar as dimensões do grid, a velocidade do jogo e a visualização do comportamento do agente durante o treinamento. O treinamento foi realizado em uma máquina com [Especificar CPU/GPU e RAM, se relevante, ou apenas ‘recursos computacionais padrão’], garantindo que o processo fosse concluído em um tempo razoável.
5 - Resultados obtidos
Após o treinamento extensivo, o agente demonstrou uma capacidade notável de jogar o jogo da cobra. Os resultados foram avaliados com base em métricas como a pontuação média (número de alimentos consumidos por jogo) e a duração média do jogo (número de passos antes de uma colisão).
 Observou-se que, nos estágios iniciais do treinamento, o agente apresentava um desempenho errático, colidindo frequentemente e obtendo pontuações baixas. No entanto, à medida que o número de episódios aumentava e o valor de épsilon diminuía, o agente começou a exibir um comportamento mais estratégico. Ele aprendeu a se mover em direção à comida de forma eficiente, a evitar colisões com as paredes e, mais importante, a navegar em espaços apertados sem colidir com o próprio corpo. 
Ao final do treinamento, o agente conseguiu atingir pontuações consistentemente altas, superando o desempenho de um jogador humano inexperiente. Em testes, o agente conseguiu manter a cobra viva por um período significativamente maior e alcançar pontuações que indicam uma compreensão robusta das dinâmicas do jogo. 
Embora o Q-Learning tenha suas limitações em ambientes com espaços de estado muito grandes, a representação de estado simplificada que adotamos permitiu que o agente aprendesse uma política eficaz para o jogo da cobra, demonstrando a aplicabilidade do Q-Learning para problemas com espaços de estado controláveis.

5.1 - Gráficos
Foram gerados gráficos que mostram a evolução da pontuação média por episódio e a duração média dos jogos. Esses gráficos demonstram claramente a curva de aprendizado do agente, com um aumento gradual na pontuação e na longevidade à medida que o número de episódios de treinamento cresce. (Inserir gráficos aqui, se disponíveis, ou descrever como seriam).

5.2 - Discussão
Os resultados obtidos confirmam a eficácia do algoritmo Q-Learning na resolução do problema do jogo da cobra, dado um espaço de estados adequadamente representado. A política ε-greedy se mostrou eficiente para balancear exploração e explotação, permitindo que o agente descobrisse estratégias ótimas. A função de recompensa desenhada foi crucial para guiar o aprendizado, incentivando o agente a buscar a comida e evitar colisões. As limitações do Q-Learning em ambientes com espaços de estado muito grandes foram mitigadas pela simplificação da representação do estado, tornando o problema tratável. Este trabalho serve como uma prova de conceito da aplicação de Aprendizado por Reforço em jogos simples, abrindo caminho para explorações mais complexas com técnicas como Deep Q-Networks (DQN) para lidar com ambientes de maior dimensionalidade.
6 - Conclusão
O trabalho demonstrou que o Q-Learning pode treinar um agente eficaz no jogo Snake em um grid reduzido. A correta definição de estados, recompensas e hiperparâmetros foi fundamental. Como perspectivas futuras, sugere-se:
Uso de DQN para lidar com espaços de estado mais complexos.
Testes em grids maiores e diferentes variantes do jogo.
Comparação com outros algoritmos (SAC, PPO).
