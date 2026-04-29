**Arquitetura do Sistema de Monitoramento e Controle IoT**

A solução foi desenvolvida utilizando uma arquitetura baseada no protocolo MQTT, estruturada sob o modelo de publicação e assinatura (Publish/Subscribe). O sistema é composto por três camadas principais: a geração de dados, o transporte via broker e a orquestração com visualização.

**Organização de Tópicos e Escalabilidade**

A decisão estratégica de maior impacto foi a estruturação hierárquica dos tópicos no formato casa/ambiente/sensor. Para a telemetria, foram utilizados os tópicos casa/sala/temp e casa/quarto/temp. Essa organização permitiu o uso de wildcards (caracteres curinga) no Node-RED, especificamente o símbolo de adição (+). Ao assinar o tópico casa/+/temp, o orquestrador torna-se capaz de processar dados de múltiplos dispositivos simultaneamente através de um único ponto de entrada, garantindo que o sistema seja escalável para novos cômodos sem necessidade de reconfiguração do fluxo principal.

**Decisões sobre Qualidade de Serviço (QoS)**

Foram implementados diferentes níveis de QoS baseados na criticidade da informação. Para os sensores de temperatura, definiu-se o QoS 0. Dado que os sensores publicam leituras em intervalos frequentes, a prioridade é a baixa latência e a economia de banda; a perda eventual de um pacote é desprezível, pois a próxima atualização corrigirá o valor em poucos segundos. Já para o controle da iluminação no tópico casa/sala/luz, configurou-se o QoS 1. Por ser um comando de atuação, é fundamental garantir que a mensagem chegue ao broker e seja processada, exigindo a confirmação de recebimento (PUBACK).

**Gerenciamento de Estado e Retenção**

Para otimizar a experiência do usuário no dashboard, aplicou-se a flag de retenção (Retain) nas mensagens de controle. Isso garante que o broker armazene o último estado enviado (ON ou OFF). Assim, quando o dashboard ou um novo dispositivo se conecta à rede, ele recebe imediatamente o status atual da lâmpada, eliminando estados de incerteza até que um novo comando seja disparado.

**Fluxo de Dados e Controle**

O fluxo de dados inicia-se no simulador em Python, que atua como Publisher de telemetria. O Node-RED atua como Subscriber, utilizando um nó de switch para rotear as mensagens baseadas no tópico de origem para seus respectivos gauges no dashboard. No sentido inverso, o dashboard atua como Publisher de comandos de controle, enviando strings de texto para o broker, que por sua vez as distribui para os atuadores ou ferramentas de monitoramento logadas no sistema.
