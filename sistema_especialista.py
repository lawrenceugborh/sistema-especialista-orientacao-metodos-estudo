import collections
import collections.abc
collections.Mapping = collections.abc.Mapping

from experta import Fact, KnowledgeEngine, Rule, MATCH, TEST

#SISTEMA ESPECIALISTA
#Fatos de entrada

class DadosEstudo(Fact):
    pass

#Fatos inferidos
class RevisaoConteudo(Fact):
    pass

class ResolucaoExercicios(Fact):
    pass

class Resumos(Fact):
    pass

class Flashcards(Fact):
    pass

class RevisaoErros(Fact):
    pass


#MOTOR DE REGRAS
class MotorEstudo(KnowledgeEngine):

    def __init__(self):
        super().__init__()

        #Variáveis para guardar os métodos recomendados
        self.revisao = False
        self.exercicios = False
        self.resumos = False
        self.flashcards = False
        self.revisao_erros = False

    #RG1 - Memorizar
    @Rule(DadosEstudo(objetivo="memorizar conteúdo"))
    def recomendar_flashcards_objetivo(self):
        self.declare(Flashcards(metodo="UTILIZAÇÃO DE FLASHCARDS"))
        self.flashcards = True

    #RG2 - Compreender
    @Rule(DadosEstudo(objetivo="compreender conceitos"))
    def recomendar_resumos_objetivo(self):
        self.declare(Resumos(metodo="ELABORAÇÃO DE RESUMOS"))
        self.resumos = True

    #RG3 - Resolver exercícios
    @Rule(DadosEstudo(objetivo="resolver exercícios"))
    def recomendar_exercicios_objetivo(self):
        self.declare(ResolucaoExercicios(metodo="RESOLUÇÃO DE EXERCÍCIOS"))
        self.exercicios = True

    #RG4 - Revisar
    @Rule(DadosEstudo(objetivo="revisar conteúdo"))
    def recomendar_revisao_objetivo(self):
        self.declare(RevisaoConteudo(metodo="REVISÃO DE CONTEÚDO"))
        self.revisao = True

    #RC1 - Conteúdo teórico ou TP 
    @Rule(DadosEstudo(tipo_conteudo=MATCH.tipo, objetivo="compreender conceitos"), TEST(lambda tipo: tipo == "teórico" or tipo == "teórico e prático"))
    def recomendar_revisao_teorico(self):
        self.declare(RevisaoConteudo(metodo="REVISÃO DE CONTEÚDO"))
        self.revisao = True

    #RC2 - Conteúdo prático ou TP
    @Rule(DadosEstudo(tipo_conteudo=MATCH.tipo, objetivo="compreender conceitos"), TEST(lambda tipo: tipo == "prático" or tipo == "teórico e prático"))
    def recomendar_exercicios_pratico(self):
        self.declare(ResolucaoExercicios(metodo="RESOLUÇÃO DE EXERCÍCIOS"))
        self.exercicios = True

    #RC3 - Conteúdo teórico ou TP para memorização
    @Rule(DadosEstudo(tipo_conteudo=MATCH.tipo, objetivo="memorizar conteúdo"), TEST(lambda tipo: tipo == "teórico" or tipo == "teórico e prático"))
    def recomendar_resumos_memorizacao(self):
        self.declare(Resumos(metodo="ELABORAÇÃO DE RESUMOS"))
        self.resumos = True

    #RC4 - Conteúdo prático ou TP para resolução
    @Rule(DadosEstudo(tipo_conteudo=MATCH.tipo, objetivo="resolver exercícios"), TEST(lambda tipo: tipo == "prático" or tipo == "teórico e prático"))
    def recomendar_revisao_erros_resolucao(self):
        self.declare(RevisaoErros(metodo="REVISÃO DE ERROS"))
        self.revisao_erros = True

    #RC5 - Conteúdo teórico ou TP para revisão
    @Rule(DadosEstudo(tipo_conteudo=MATCH.tipo, objetivo="revisar conteúdo"), TEST(lambda tipo: tipo == "teórico" or tipo == "teórico e prático"))
    def recomendar_resumos_revisao(self):
        self.declare(Resumos(metodo="ELABORAÇÃO DE RESUMOS"))
        self.resumos = True

    #RC6 - Tempo menor ou igual a 1 hora
    @Rule(DadosEstudo(tempo=MATCH.tempo), TEST(lambda tempo: tempo == "até 30 minutos" or tempo == "30 minutos a 1 hora"))
    def recomendar_flashcards_tempo(self):
        self.declare(Flashcards(metodo="UTILIZAÇÃO DE FLASHCARDS"))
        self.flashcards = True

    #RC7 - Tempo maior que 1 hora
    @Rule(DadosEstudo(tempo="mais de 1 hora"))
    def recomendar_revisao_tempo(self):
        self.declare(RevisaoConteudo(metodo="REVISÃO DE CONTEÚDO"))
        self.revisao = True

    #RC8 - Avaliação próxima
    @Rule(DadosEstudo(proximidade_avaliacao=MATCH.proximidade), TEST(lambda proximidade: proximidade == "dentro de uma semana" or proximidade == "próximos dias"))
    def recomendar_revisao_avaliacao_proxima(self):
        self.declare(RevisaoConteudo(metodo="REVISÃO DE CONTEÚDO"))
        self.revisao = True

    #RC9 - Avaliação distante
    @Rule(DadosEstudo(proximidade_avaliacao="mais de uma semana"))
    def recomendar_resumos_avaliacao_distante(self):
        self.declare(Resumos(metodo="ELABORAÇÃO DE RESUMOS"))
        self.resumos = True

    #RC10 - Dificuldade baixa ou média
    @Rule(DadosEstudo(dificuldade=MATCH.dificuldade), TEST(lambda dificuldade: dificuldade == "baixa" or dificuldade == "média"))
    def recomendar_revisao_dificuldade(self):
        self.declare(RevisaoConteudo(metodo="REVISÃO DE CONTEÚDO"))
        self.revisao = True

    #RC11 - Dificuldade alta
    @Rule(DadosEstudo(dificuldade="alta"))
    def recomendar_revisao_erros_dificuldade(self):
        self.declare(RevisaoErros(metodo="REVISÃO DE ERROS"))
        self.revisao_erros = True


#ENTRADA DO ESTUDANTE
print("SISTEMA ESPECIALISTA PARA ORIENTAÇÃO DE MÉTODOS DE ESTUDO")

tipo_conteudo = input("\nTipo de conteúdo (teórico, prático ou teórico e prático): ").lower()
dificuldade = input("Dificuldade (baixa, média ou alta): ").lower()
tempo = input("Tempo disponível (até 30 minutos, 30 minutos a 1 hora ou mais de 1 hora): ").lower()
proximidade_avaliacao = input("Proximidade da avaliação (mais de uma semana, dentro de uma semana ou próximos dias): ").lower()
objetivo = input("Objetivo (compreender conceitos, memorizar conteúdo, resolver exercícios ou revisar conteúdo): ").lower()

#EXECUÇÃO DO SISTEMA ESPECIALISTA
engine = MotorEstudo()
engine.reset()

engine.declare(
    DadosEstudo(
        tipo_conteudo=tipo_conteudo, 
        dificuldade=dificuldade, 
        tempo=tempo, 
        proximidade_avaliacao=proximidade_avaliacao, 
        objetivo=objetivo
    )
)

engine.run()

#RESULTADO
print("\nRESULTADO DO SISTEMA ESPECIALISTA")

print("\nDados informados:")
print(f"Tipo de conteúdo: {tipo_conteudo}")
print(f"Dificuldade: {dificuldade}")
print(f"Tempo disponível: {tempo}")
print(f"Proximidade da avaliação: {proximidade_avaliacao}")
print(f"Objetivo: {objetivo}")

print("\nMétodos de estudo recomendados:")

if engine.revisao == True:
    print("- Revisão de conteúdo")

if engine.exercicios == True:
    print("- Resolução de exercícios")

if engine.resumos == True:
    print("- Elaboração de resumos")

if engine.flashcards == True:
    print("- Utilização de flashcards")

if engine.revisao_erros == True:
    print("- Revisão de erros")