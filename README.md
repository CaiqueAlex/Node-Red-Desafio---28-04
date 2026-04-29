**Grupo:**
Emerson Caique Alexandre Felizardo - 1976712
Hugo Pacheco Medeiros - 1977089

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

**Como rodar o projeto na sua máquina**

Para facilitar a correção e o teste, aqui está o caminho das pedras para configurar o ambiente e ver tudo funcionando:

1. Preparando o terreno com Python
Eu utilizei um ambiente virtual (venv) para manter as bibliotecas organizadas. Para ativar aí, faça o seguinte:

Crie e ative o ambiente:
No terminal, dentro da pasta do projeto, rode:
python -m venv venv
Depois, ative com .\venv\Scripts\activate (Windows) ou source venv/bin/activate (Linux/Mac).

Instale o essencial:
Só precisei da biblioteca Paho MQTT para a comunicação. Instale com:
pip install paho-mqtt

2. Colocando os sensores para rodar
Com o ambiente pronto, basta iniciar o simulador:
python simulador.py
Você vai ver no terminal que ele já começa a "cuspir" os dados de temperatura da sala e do quarto para o broker da HiveMQ.

3. Levando a lógica para o Node-RED
Para não ter que reconstruir todos os nós na mão, eu exportei o fluxo completo. Para usar:

Abra o seu Node-RED.

Vá no menu do canto superior direito e clique em Import.

Carregue o arquivo flows.json que está aqui no repositório.

Dê um Deploy (o botão vermelho no topo).

Dica: Verifique se os nós MQTT ficaram com a bolinha verde de "connected".

4. Onde a mágica acontece (Dashboard)
Agora é só abrir a interface visual:

Acesse: http://localhost:1880/ui (ou o link do seu FlowFuse).

Lá você vai ver os gráficos se mexendo sozinhos com os dados do Python e o botão para controlar a luz da sala.
