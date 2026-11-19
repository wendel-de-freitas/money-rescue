# Builds site/case-page.html, the Money Rescue case study served at wendelfreitas.com/money-rescue/
# English is baked into the HTML; Spanish and Portuguese swap in from the same dictionary.
import json, pathlib, html

root = pathlib.Path(__file__).resolve().parent.parent
R = 'https://raw.githubusercontent.com/wendel-crypto/money-rescue/main/docs/'
C = {
'title': ['Money Rescue — Cash pickup app case study | Wendel Freitas', 'Money Rescue — Caso de estudio de app de retiro de efectivo | Wendel Freitas', 'Money Rescue — Case de app de saque em dinheiro | Wendel Freitas'],
'back': ['← Cases / App', '← Casos / App', '← Cases / App'],
'eyebrow': ['Product concept · Mobile app · Fintech UX', 'Concepto de producto · App móvil · UX fintech', 'Conceito de produto · App mobile · UX fintech'],
'lede': ['A cash pickup app for Miami. Choose $20, $50 or $100, walk to a partner store in Brickell, show a QR code and leave with cash in hand. Ten screens, taken from wireframe to working prototype.',
         'Una app de retiro de efectivo para Miami. Elige $20, $50 o $100, camina a un comercio aliado en Brickell, muestra un código QR y sal con efectivo en mano. Diez pantallas, del wireframe al prototipo funcional.',
         'Um app de saque em dinheiro para Miami. Escolha $20, $50 ou $100, vá até um comércio parceiro em Brickell, mostre um QR Code e saia com dinheiro em mãos. Dez telas, do wireframe ao protótipo funcional.'],
'b1': ['Try the prototype ↓', 'Prueba el prototipo ↓', 'Teste o protótipo ↓'], 'b2': ['Full screen', 'Pantalla completa', 'Tela cheia'], 'open': ['Open the live prototype', 'Abrir el prototipo en vivo', 'Abrir o protótipo ao vivo'], 'ovt': ['Money Rescue · live prototype', 'Money Rescue · prototipo en vivo', 'Money Rescue · protótipo ao vivo'], 'close': ['Close ✕', 'Cerrar ✕', 'Fechar ✕'], 'b3': ['View the code ↗', 'Ver el código ↗', 'Ver o código ↗'],
'f1': ['Screens in the flow', 'Pantallas en el flujo', 'Telas no fluxo'], 'f2': ['Amounts, no keypad math', 'Montos, sin cuentas', 'Valores, sem contas'], 'f3': ['Languages', 'Idiomas', 'Idiomas'], 'f4': ['File, no build step', 'Archivo, sin compilación', 'Arquivo, sem build'],
'pe': ['The problem', 'El problema', 'O problema'], 'ph': ['Needing cash should not mean hunting for an ATM.', 'Necesitar efectivo no debería ser buscar un cajero.', 'Precisar de dinheiro não deveria ser caçar um caixa eletrônico.'],
'p1': ['Cash still settles the small moments: a tip, a valet, a market stall, a friend who does not use the same payment app. When you need it, the nearest machine is often out of network, out of service or a long walk in the wrong direction.',
       'El efectivo todavía resuelve los momentos pequeños: una propina, un valet, un puesto de mercado, un amigo que no usa la misma app de pagos. Cuando lo necesitas, el cajero más cercano suele ser de otra red, estar fuera de servicio o quedar lejos.',
       'O dinheiro ainda resolve os pequenos momentos: uma gorjeta, um manobrista, uma barraca de feira, um amigo que não usa o mesmo app de pagamento. Quando você precisa, o caixa mais próximo costuma ser de outra rede, estar fora do ar ou ficar longe.'],
'p2': ['Meanwhile every block already has a till with cash in it. Money Rescue treats neighborhood stores as the network: the app holds the amount against your debit card, sends you to a partner counter, and a QR code plus a six-digit confirmation releases the cash.',
       'Mientras tanto, cada cuadra ya tiene una caja con efectivo. Money Rescue usa los comercios del barrio como red: la app reserva el monto en tu tarjeta de débito, te lleva a un mostrador aliado, y un código QR más una confirmación de seis dígitos liberan el efectivo.',
       'Enquanto isso, cada quarteirão já tem um caixa com dinheiro. O Money Rescue usa o comércio do bairro como rede: o app reserva o valor no seu cartão de débito, leva você a um balcão parceiro, e um QR Code mais uma confirmação de seis dígitos liberam o dinheiro.'],
'p3': ['The whole flow is built to be finished one-handed on a sidewalk, in under a minute of taps.', 'Todo el flujo está pensado para completarse con una mano en la acera, en menos de un minuto de toques.', 'Todo o fluxo foi pensado para ser concluído com uma mão na calçada, em menos de um minuto de toques.'],
'te': ['Interactive prototype', 'Prototipo interactivo', 'Protótipo interativo'], 'th': ['Use it right here.', 'Úsalo aquí mismo.', 'Use aqui mesmo.'],
'tp': ['This is the working prototype, not a video. Sign in with the demo details, pick an amount, switch partner locations on the map, change how you get there and confirm with code 123456. Or jump to a step:',
       'Este es el prototipo real, no un video. Entra con los datos de prueba, elige un monto, cambia de punto aliado en el mapa, cambia cómo llegar y confirma con el código 123456. O ve directo a un paso:',
       'Este é o protótipo de verdade, não um vídeo. Entre com os dados de teste, escolha um valor, troque de ponto parceiro no mapa, mude como chegar e confirme com o código 123456. Ou vá direto a uma etapa:'],
'j1': ['Sign in', 'Entrar', 'Entrar'], 'j1s': ['Demo details are prefilled; switch language here', 'Datos de prueba listos; cambia el idioma aquí', 'Dados de teste preenchidos; troque o idioma aqui'],
'j2': ['Choose an amount', 'Elige un monto', 'Escolha um valor'], 'j2s': ['Three amounts, then swipe the review card', 'Tres montos; luego desliza la tarjeta', 'Três valores; depois arraste o cartão'],
'j3': ['Find a location', 'Encuentra un punto', 'Encontre um ponto'], 'j3s': ['Tap a pin to switch between three partners', 'Toca un pin para cambiar entre tres aliados', 'Toque em um pin para trocar entre três parceiros'],
'j4': ['Plan the trip', 'Planea el trayecto', 'Planeje o trajeto'], 'j4s': ['Car, walk or Metromover; the route redraws', 'Auto, a pie o Metromover; la ruta se redibuja', 'Carro, a pé ou Metromover; a rota é redesenhada'],
'j5': ['Show the QR code', 'Muestra el QR', 'Mostre o QR Code'], 'j5s': ['A code that refreshes every five minutes', 'Un código que se renueva cada cinco minutos', 'Um código que renova a cada cinco minutos'],
'j6': ['Confirm and get the receipt', 'Confirma y recibe el comprobante', 'Confirme e receba o comprovante'], 'j6s': ['Try a wrong code first, then 123456', 'Prueba un código incorrecto y luego 123456', 'Tente um código errado e depois 123456'],
'note': ['Demo data · invented partner locations · nothing you type is saved', 'Datos de prueba · puntos aliados inventados · nada se guarda', 'Dados de teste · pontos parceiros fictícios · nada é salvo'],
'se': ['Screens', 'Pantallas', 'Telas'], 'sh': ['Ten screens, four stages: amount, place, pickup, proof.', 'Diez pantallas, cuatro etapas: monto, lugar, retiro, comprobante.', 'Dez telas, quatro etapas: valor, lugar, retirada, comprovante.'],
'xe': ['Process', 'Proceso', 'Processo'], 'xh': ['From a São Paulo wireframe to a Miami product.', 'De un wireframe de São Paulo a un producto de Miami.', 'De um wireframe de São Paulo a um produto de Miami.'],
'x1': ['The concept started in Figma as a ten-step low-fidelity flow in Portuguese, priced in reais with a partner point in Pinheiros. The wireframes fixed the order of decisions before any color existed: how much, where, how to get there, how to prove it.',
       'El concepto empezó en Figma como un flujo de baja fidelidad de diez pasos en portugués, en reales y con un punto aliado en Pinheiros. Los wireframes fijaron el orden de las decisiones antes de que existiera el color: cuánto, dónde, cómo llegar y cómo comprobarlo.',
       'O conceito começou no Figma como um fluxo de baixa fidelidade com dez etapas em português, em reais e com um ponto parceiro em Pinheiros. Os wireframes fixaram a ordem das decisões antes de existir cor: quanto, onde, como chegar e como comprovar.'],
'x2': ['The high-fidelity pass added the navy and blue system, a color for each amount and a single component set for fields, panels and buttons. This build moves it to Miami: US dollars, a Brickell and Downtown map, Metromover as the transit option, and English, Spanish and Portuguese from one file.',
       'La alta fidelidad sumó el sistema azul marino y azul, un color por monto y un solo set de componentes para campos, paneles y botones. Esta versión lo lleva a Miami: dólares, un mapa de Brickell y Downtown, Metromover como opción de transporte, e inglés, español y portugués desde un solo archivo.',
       'A alta fidelidade trouxe o sistema azul-marinho e azul, uma cor por valor e um único conjunto de componentes para campos, painéis e botões. Esta versão leva o app para Miami: dólares, um mapa de Brickell e Downtown, Metromover como opção de transporte, e inglês, espanhol e português em um único arquivo.'],
'w1': ['Low-fidelity wireframes', 'Wireframes de baja fidelidad', 'Wireframes de baixa fidelidade'], 'w2': ['High-fidelity design', 'Diseño de alta fidelidad', 'Design de alta fidelidade'],
'de': ['Design decisions', 'Decisiones de diseño', 'Decisões de design'], 'dh': ['Six choices that keep the flow short.', 'Seis decisiones que mantienen corto el flujo.', 'Seis escolhas que mantêm o fluxo curto.'],
'd1h': ['Three amounts, not a keypad', 'Tres montos, no un teclado', 'Três valores, não um teclado'], 'd1': ['Fixed amounts match what a store till can pay out and remove a typing step. Each one has its own color, so the review card confirms the choice before you read it.', 'Los montos fijos coinciden con lo que una caja puede entregar y eliminan un paso de escritura. Cada uno tiene su color, así la tarjeta confirma la elección antes de leerla.', 'Valores fixos combinam com o que um caixa consegue pagar e eliminam uma etapa de digitação. Cada um tem sua cor, então o cartão confirma a escolha antes da leitura.'],
'd2h': ['Amount before location', 'Monto antes que lugar', 'Valor antes do lugar'], 'd2': ['Asking how much first means the map only shows partners that can cover it. The review screen says so, which answers the question people ask at that point.', 'Preguntar cuánto primero hace que el mapa solo muestre aliados que pueden cubrirlo. La pantalla de revisión lo dice, y responde la duda de ese momento.', 'Perguntar quanto primeiro faz o mapa mostrar só parceiros que cobrem o valor. A tela de revisão avisa isso, e responde a dúvida daquele momento.'],
'd3h': ['A four-part progress bar', 'Una barra de cuatro partes', 'Uma barra de quatro partes'], 'd3': ['Ten screens feel long; four stages do not. The bar counts stages, so two screens can share a segment without the flow looking stalled.', 'Diez pantallas se sienten largas; cuatro etapas no. La barra cuenta etapas, así dos pantallas comparten un segmento sin que el flujo parezca detenido.', 'Dez telas parecem muito; quatro etapas não. A barra conta etapas, então duas telas dividem um segmento sem o fluxo parecer parado.'],
'd4h': ['Travel time per mode', 'Tiempo por medio', 'Tempo por modo'], 'd4': ['Car, walk and Metromover each show minutes on the tile, so the choice is a comparison instead of three taps to find out.', 'Auto, a pie y Metromover muestran los minutos en el botón, así la elección es una comparación y no tres toques para averiguarlo.', 'Carro, a pé e Metromover mostram os minutos no botão, então a escolha é uma comparação e não três toques para descobrir.'],
'd5h': ['Two factors at the counter', 'Dos factores en el mostrador', 'Dois fatores no balcão'], 'd5': ['The QR code identifies the withdrawal and the six-digit code confirms the person. The code refreshes on a timer, and a wrong entry explains what to do next.', 'El QR identifica el retiro y el código de seis dígitos confirma a la persona. El código se renueva con un temporizador y un error explica qué hacer.', 'O QR identifica o saque e o código de seis dígitos confirma a pessoa. O código renova com um temporizador e um erro explica o que fazer.'],
'd6h': ['A receipt you can show', 'Un comprobante que se puede mostrar', 'Um comprovante que dá para mostrar'], 'd6': ['Amount, location, reference, time and status on one screen, with the amount largest. It is the screen a cashier or a support agent would ask to see.', 'Monto, punto, referencia, hora y estado en una sola pantalla, con el monto más grande. Es la pantalla que pediría ver un cajero o un agente de soporte.', 'Valor, local, referência, hora e status em uma tela, com o valor em destaque. É a tela que um caixa ou um atendente pediria para ver.'],
'ye': ['Design system', 'Sistema de diseño', 'Design system'], 'yh': ['Calm navy, one working blue, a color per amount.', 'Azul marino sereno, un azul de acción, un color por monto.', 'Azul-marinho calmo, um azul de ação, uma cor por valor.'],
'y1': ['Money apps earn trust by being quiet. White screens, navy for anything that holds value (the card, the QR code, the receipt total) and one blue for every action. Coral, blue and navy mark $20, $50 and $100.',
       'Las apps de dinero ganan confianza siendo discretas. Pantallas blancas, azul marino para todo lo que guarda valor (la tarjeta, el QR, el total del comprobante) y un solo azul para cada acción. Coral, azul y azul marino marcan $20, $50 y $100.',
       'Apps de dinheiro ganham confiança sendo discretos. Telas brancas, azul-marinho para tudo que guarda valor (o cartão, o QR, o total do comprovante) e um único azul para cada ação. Coral, azul e azul-marinho marcam $20, $50 e $100.'],
'y2': ['Type is Source Sans in three weights. Targets are 44 pixels or larger, the primary action sits in the thumb zone on every screen, and the app works with a keyboard and respects reduced motion.',
       'La tipografía es Source Sans en tres pesos. Los objetivos táctiles miden 44 píxeles o más, la acción principal queda en la zona del pulgar en cada pantalla, y la app funciona con teclado y respeta el movimiento reducido.',
       'A tipografia é Source Sans em três pesos. Os alvos de toque têm 44 pixels ou mais, a ação principal fica na zona do polegar em todas as telas, e o app funciona com teclado e respeita movimento reduzido.'],
're': ['My role', 'Mi rol', 'Meu papel'], 'rh': ['Concept, UX and visual design. Built with Claude.', 'Concepto, UX y diseño visual. Construido con Claude.', 'Conceito, UX e design visual. Construído com Claude.'],
'r1': ['I defined the flow, drew the wireframes and the high-fidelity screens in Figma, and directed the Miami adaptation. The prototype was written with Claude as a single HTML file with no framework or build step.',
       'Definí el flujo, dibujé los wireframes y las pantallas de alta fidelidad en Figma, y dirigí la adaptación a Miami. El prototipo se escribió con Claude como un solo archivo HTML, sin framework ni compilación.',
       'Defini o fluxo, desenhei os wireframes e as telas de alta fidelidade no Figma, e dirigi a adaptação para Miami. O protótipo foi escrito com Claude como um único arquivo HTML, sem framework nem build.'],
'r2': ['For a real launch the open work is the regulated part: a licensed money-transmission partner, card authorization holds, partner onboarding with till limits, and fraud controls around the confirmation code.',
       'Para un lanzamiento real falta la parte regulada: un socio con licencia de transmisión de dinero, retenciones de autorización en tarjeta, alta de aliados con límites de caja y controles de fraude alrededor del código.',
       'Para um lançamento real falta a parte regulada: um parceiro licenciado para transmissão de dinheiro, pré-autorização no cartão, cadastro de parceiros com limites de caixa e controles de fraude em torno do código.'],
'fh': ['Have a product idea that needs to feel real?', '¿Tienes una idea de producto que necesita sentirse real?', 'Tem uma ideia de produto que precisa parecer real?'],
'fp': ['I take concepts from a wireframe to a prototype people can use, then shape the growth plan around it.', 'Llevo conceptos de un wireframe a un prototipo que la gente puede usar, y luego armo el plan de crecimiento alrededor.', 'Levo conceitos de um wireframe a um protótipo que as pessoas conseguem usar, e depois monto o plano de crescimento em volta.'],
'fb': ['Start a conversation →', 'Empecemos a conversar →', 'Vamos conversar →'],
'all': ['All cases', 'Todos los casos', 'Todos os cases'],
'n1': ['Home', 'Inicio', 'Início'], 'n2': ['Services', 'Servicios', 'Serviços'], 'n3': ['Cases', 'Casos', 'Cases'], 'n4': ['About', 'Sobre mí', 'Sobre'], 'n5': ['Contact', 'Contacto', 'Contato'], 'n6': ['Get Free Audit →', 'Auditoría gratis →', 'Auditoria grátis →'],
}
S = [('01-signin', ['Sign in', 'Entrar', 'Entrar'], ['Brand, promise and prefilled demo details. Language switches without leaving the screen.', 'Marca, promesa y datos de prueba listos. El idioma cambia sin salir de la pantalla.', 'Marca, promessa e dados de teste preenchidos. O idioma troca sem sair da tela.']),
     ('02-register', ['Create account', 'Crear cuenta', 'Criar conta'], ['Four fields and a plain note about what happens to the data.', 'Cuatro campos y una nota clara sobre qué pasa con los datos.', 'Quatro campos e uma nota clara sobre o que acontece com os dados.']),
     ('03-payment', ['Payment method', 'Método de pago', 'Forma de pagamento'], ['The debit card on file, masked, with the name from the previous step.', 'La tarjeta de débito registrada, enmascarada, con el nombre del paso anterior.', 'O cartão de débito cadastrado, mascarado, com o nome da etapa anterior.']),
     ('04-amount', ['Choose an amount', 'Elige un monto', 'Escolha um valor'], ['Three amounts, each with its own color. One tap moves on.', 'Tres montos, cada uno con su color. Un toque avanza.', 'Três valores, cada um com sua cor. Um toque avança.']),
     ('05-review', ['Review the amount', 'Revisa el monto', 'Revise o valor'], ['Swipe or use the arrows to change it; the card color follows the amount.', 'Desliza o usa las flechas para cambiarlo; el color sigue al monto.', 'Arraste ou use as setas para trocar; a cor acompanha o valor.']),
     ('06-location', ['Find a location', 'Encuentra un punto', 'Encontre um ponto'], ['Three partner pins around Brickell and Downtown. Tap one to select it.', 'Tres pines aliados entre Brickell y Downtown. Toca uno para elegirlo.', 'Três pins parceiros entre Brickell e Downtown. Toque em um para escolher.']),
     ('07-route', ['Plan the trip', 'Planea el trayecto', 'Planeje o trajeto'], ['The route draws on the map and each mode shows its minutes.', 'La ruta se dibuja en el mapa y cada medio muestra sus minutos.', 'A rota é desenhada no mapa e cada modo mostra seus minutos.']),
     ('08-qr', ['Show the QR code', 'Muestra el QR', 'Mostre o QR Code'], ['Amount on top, code in the middle, partner name below. It refreshes on a timer.', 'Monto arriba, código al centro, aliado abajo. Se renueva con un temporizador.', 'Valor em cima, código no meio, parceiro embaixo. Renova com um temporizador.']),
     ('09-code', ['Enter the code', 'Ingresa el código', 'Digite o código'], ['A large keypad and six slots. A wrong code explains itself.', 'Un teclado grande y seis espacios. Un código incorrecto se explica solo.', 'Um teclado grande e seis espaços. Um código errado se explica sozinho.']),
     ('10-receipt', ['Receipt', 'Comprobante', 'Comprovante'], ['Amount, location, reference, time and status in one view.', 'Monto, punto, referencia, hora y estado en una sola vista.', 'Valor, local, referência, hora e status em uma só tela.'])]

# --- Version 2: full account app in a Vice City look -------------------------------------------------
C.update({
'lede': ['A cash pickup app for Miami, dressed in neon. See what you can withdraw today, search partner stores from Brickell to South Beach, earn cashback, show a QR code and leave with cash in hand. Taken from Figma wireframes to a working prototype.',
         'Una app de retiro de efectivo para Miami, vestida de neón. Mira cuánto puedes retirar hoy, busca comercios aliados de Brickell a South Beach, gana cashback, muestra un código QR y sal con efectivo en mano. De wireframes en Figma a un prototipo funcional.',
         'Um app de saque em dinheiro para Miami, vestido de neon. Veja quanto dá para sacar hoje, busque comércios parceiros de Brickell a South Beach, ganhe cashback, mostre um QR Code e saia com dinheiro em mãos. De wireframes no Figma a um protótipo funcional.'],
'f1': ['Screens', 'Pantallas', 'Telas'], 'f2': ['Partner places to search', 'Lugares aliados para buscar', 'Locais parceiros para buscar'],
'tp': ['This is the working prototype, not a video. Withdraw from the dashboard, search and favorite places, pick a cashback option, confirm with code 123456 and watch the balance, limits and receipts update. Or jump to a part:',
       'Este es el prototipo real, no un video. Retira desde el panel, busca y guarda lugares, elige una opción de cashback, confirma con el código 123456 y mira cómo cambian el saldo, los límites y los recibos. O ve directo a una parte:',
       'Este é o protótipo de verdade, não um vídeo. Saque pelo painel, busque e favorite locais, escolha uma opção de cashback, confirme com o código 123456 e veja saldo, limites e recibos mudarem. Ou vá direto a uma parte:'],
'j1': ['Dashboard', 'Panel', 'Painel'], 'j1s': ['Balance, today’s limit, favorites and recent receipts', 'Saldo, límite de hoy, favoritos y recibos recientes', 'Saldo, limite de hoje, favoritos e recibos recentes'],
'j2': ['Search places', 'Buscar lugares', 'Buscar locais'], 'j2s': ['Type “beach”, filter by open now, tap a heart', 'Escribe “beach”, filtra por abierto ahora, toca un corazón', 'Digite “beach”, filtre por aberto agora, toque em um coração'],
'j3': ['Withdraw', 'Retirar', 'Sacar'], 'j3s': ['Amounts lock when they pass your limit', 'Los montos se bloquean si pasan tu límite', 'Os valores travam quando passam do limite'],
'j4': ['Route', 'Ruta', 'Rota'], 'j4s': ['Car, walk or transit; the neon route redraws', 'Auto, a pie o transporte; la ruta de neón se redibuja', 'Carro, a pé ou transporte; a rota neon é redesenhada'],
'j5': ['Cashback', 'Cashback', 'Cashback'], 'j5s': ['Move it to your balance or choose where it goes', 'Pásalo a tu saldo o elige a dónde va', 'Passe para o saldo ou escolha para onde vai'],
'j6': ['Receipts', 'Recibos', 'Recibos'], 'j6s': ['Filter the history and open a ticket', 'Filtra el historial y abre un comprobante', 'Filtre o histórico e abra um comprovante'],
'note': ['Demo data · invented partner places · photos from Unsplash · nothing is saved', 'Datos de prueba · lugares aliados inventados · fotos de Unsplash · nada se guarda', 'Dados de teste · locais parceiros fictícios · fotos do Unsplash · nada é salvo'],
'sh': ['Fourteen screens around one loop: check, choose, pick up, keep the proof.', 'Catorce pantallas alrededor de un ciclo: revisar, elegir, retirar, guardar el comprobante.', 'Catorze telas em torno de um ciclo: conferir, escolher, retirar, guardar o comprovante.'],
'xh': ['From a São Paulo wireframe to a Vice City product.', 'De un wireframe de São Paulo a un producto Vice City.', 'De um wireframe de São Paulo a um produto Vice City.'],
'x2': ['The high-fidelity pass settled the components and the four-stage flow. This build moves it to Miami and grows it into a full account: a dashboard with balance and limits, partner search with favorites, cashback, a receipt history and settings, in English, Spanish and Portuguese from one file.',
       'La alta fidelidad definió los componentes y el flujo de cuatro etapas. Esta versión lo lleva a Miami y lo convierte en una cuenta completa: un panel con saldo y límites, búsqueda de aliados con favoritos, cashback, historial de recibos y ajustes, en inglés, español y portugués desde un solo archivo.',
       'A alta fidelidade definiu os componentes e o fluxo de quatro etapas. Esta versão leva o app para Miami e o transforma em uma conta completa: um painel com saldo e limites, busca de parceiros com favoritos, cashback, histórico de recibos e ajustes, em inglês, espanhol e português em um único arquivo.'],
'dh': ['Six choices that keep money clear under all that neon.', 'Seis decisiones que mantienen claro el dinero bajo tanto neón.', 'Seis escolhas que mantêm o dinheiro claro sob tanto neon.'],
'd1h': ['The limit sits next to the balance', 'El límite va junto al saldo', 'O limite fica ao lado do saldo'], 'd1': ['The dashboard answers “how much can I take out right now” in one card: available balance, today’s limit as a meter and quick amounts that grey out when they no longer fit.', 'El panel responde “cuánto puedo retirar ahora” en una tarjeta: saldo disponible, el límite de hoy como medidor y montos rápidos que se apagan cuando ya no caben.', 'O painel responde “quanto posso sacar agora” em um cartão: saldo disponível, o limite de hoje como medidor e valores rápidos que apagam quando não cabem mais.'],
'd2h': ['Limits explain themselves', 'Los límites se explican solos', 'Os limites se explicam'], 'd2': ['Per-withdrawal, daily and 30-day limits each have a meter. When an amount is blocked the app says which limit it hit instead of just disabling the button.', 'Los límites por retiro, diario y de 30 días tienen medidor. Cuando un monto se bloquea, la app dice qué límite tocó en vez de solo apagar el botón.', 'Os limites por saque, diário e de 30 dias têm medidor. Quando um valor é bloqueado, o app diz qual limite foi atingido em vez de só desativar o botão.'],
'd3h': ['Search that forgives', 'Una búsqueda que perdona', 'Uma busca que perdoa'], 'd3': ['One field matches name, street or neighborhood, and chips narrow to favorites, open now or an area. The map and the list filter together.', 'Un solo campo busca por nombre, calle o barrio, y los chips filtran por favoritos, abierto ahora o zona. El mapa y la lista se filtran juntos.', 'Um único campo busca por nome, rua ou bairro, e os chips filtram por favoritos, aberto agora ou região. O mapa e a lista filtram juntos.'],
'd4h': ['Places show what they can pay', 'Los lugares muestran cuánto pueden pagar', 'Os locais mostram quanto podem pagar'], 'd4': ['Every card carries hours, the most it pays out and the cashback you would earn on this amount, so nobody walks to a counter that cannot help.', 'Cada tarjeta muestra horario, el máximo que entrega y el cashback que ganarías con este monto, para que nadie camine a un mostrador que no puede ayudar.', 'Cada cartão mostra horário, o máximo que paga e o cashback que você ganharia com este valor, para ninguém ir até um balcão que não pode ajudar.'],
'd5h': ['Cashback is a choice, not a surprise', 'El cashback es una elección, no una sorpresa', 'Cashback é escolha, não surpresa'], 'd5': ['Before confirming you choose where it goes: your balance, cash at the next pickup or a beach cleanup. The receipt records the choice.', 'Antes de confirmar eliges a dónde va: tu saldo, efectivo en el próximo retiro o una limpieza de playa. El comprobante guarda la elección.', 'Antes de confirmar você escolhe para onde vai: seu saldo, dinheiro no próximo saque ou uma limpeza de praia. O comprovante registra a escolha.'],
'd6h': ['Receipts are tickets', 'Los recibos son boletos', 'Recibos são bilhetes'], 'd6': ['Each withdrawal becomes a ticket with the place photo, amount, fee, cashback and time, and a button to repeat it at the same counter.', 'Cada retiro se vuelve un boleto con la foto del lugar, monto, comisión, cashback y hora, y un botón para repetirlo en el mismo mostrador.', 'Cada saque vira um bilhete com a foto do local, valor, taxa, cashback e hora, e um botão para repetir no mesmo balcão.'],
'yh': ['Night purple, sunset pink, ocean cyan.', 'Morado nocturno, rosa atardecer, cian océano.', 'Roxo noturno, rosa pôr do sol, ciano oceano.'],
'y1': ['The look comes from Miami after dark: Ocean Drive neon, a striped sun, palm silhouettes. Pink-to-orange marks every action, cyan marks money coming back to you, and photographs of Brickell and South Beach stand in for the neighborhoods.',
       'El estilo viene de Miami de noche: el neón de Ocean Drive, un sol a rayas, siluetas de palmeras. El rosa a naranja marca cada acción, el cian marca el dinero que vuelve a ti, y fotos de Brickell y South Beach representan los barrios.',
       'O visual vem de Miami à noite: o neon da Ocean Drive, um sol listrado, silhuetas de palmeiras. O rosa ao laranja marca cada ação, o ciano marca o dinheiro que volta para você, e fotos de Brickell e South Beach representam os bairros.'],
'y2': ['Type is Outfit for the interface with a Yellowtail script for the sign. Targets are 42 pixels or larger, numbers use tabular figures, and the app works with a keyboard and respects reduced motion.',
       'La tipografía es Outfit para la interfaz con una script Yellowtail para el letrero. Los objetivos táctiles miden 42 píxeles o más, los números usan cifras tabulares, y la app funciona con teclado y respeta el movimiento reducido.',
       'A tipografia é Outfit na interface com a script Yellowtail no letreiro. Os alvos de toque têm 42 pixels ou mais, os números usam algarismos tabulares, e o app funciona com teclado e respeita movimento reduzido.'],
'r1': ['I defined the flow, drew the wireframes and the high-fidelity screens in Figma, and directed the Miami adaptation and the Vice City restyle. The prototype was written with Claude as a single HTML file with no framework. Photos are from Unsplash.',
       'Definí el flujo, dibujé los wireframes y las pantallas de alta fidelidad en Figma, y dirigí la adaptación a Miami y el rediseño Vice City. El prototipo se escribió con Claude como un solo archivo HTML, sin framework. Las fotos son de Unsplash.',
       'Defini o fluxo, desenhei os wireframes e as telas de alta fidelidade no Figma, e dirigi a adaptação para Miami e o redesenho Vice City. O protótipo foi escrito com Claude como um único arquivo HTML, sem framework. As fotos são do Unsplash.'],
})
S = [('01-signin', ['Sign in', 'Entrar', 'Entrar'], ['A neon sign over the Miami skyline, with demo details prefilled.', 'Un letrero de neón sobre el skyline de Miami, con datos de prueba listos.', 'Um letreiro neon sobre o skyline de Miami, com dados de teste preenchidos.']),
     ('02-home', ['Dashboard', 'Panel', 'Painel'], ['Balance, today’s limit, quick amounts, cashback, favorites and recent receipts.', 'Saldo, límite de hoy, montos rápidos, cashback, favoritos y recibos recientes.', 'Saldo, limite de hoje, valores rápidos, cashback, favoritos e recibos recentes.']),
     ('03-places', ['Places', 'Lugares', 'Locais'], ['Search, filter chips, a neon map and partner cards with hours and cashback.', 'Búsqueda, chips de filtro, un mapa de neón y tarjetas con horario y cashback.', 'Busca, chips de filtro, um mapa neon e cartões com horário e cashback.']),
     ('04-place', ['Place details', 'Detalle del lugar', 'Detalhe do local'], ['Hours, distance, cash on hand and cashback, with one button to withdraw there.', 'Horario, distancia, efectivo disponible y cashback, con un botón para retirar ahí.', 'Horário, distância, dinheiro disponível e cashback, com um botão para sacar ali.']),
     ('05-amount', ['Amount', 'Monto', 'Valor'], ['Four presets, a stepper for other amounts and a clear reason when one is blocked.', 'Cuatro montos, un selector para otros y una razón clara cuando uno se bloquea.', 'Quatro valores, um seletor para outros e um motivo claro quando um é bloqueado.']),
     ('06-review', ['Review and cashback', 'Revisión y cashback', 'Revisão e cashback'], ['Swipe the amount, then choose where the cashback goes.', 'Desliza el monto y elige a dónde va el cashback.', 'Arraste o valor e escolha para onde vai o cashback.']),
     ('07-pick', ['Pick a place', 'Elegir lugar', 'Escolher local'], ['The same search inside the flow, now showing cashback in dollars for this amount.', 'La misma búsqueda dentro del flujo, ahora con el cashback en dólares para este monto.', 'A mesma busca dentro do fluxo, agora com o cashback em dólares para este valor.']),
     ('08-route', ['Route', 'Ruta', 'Rota'], ['A glowing route across the causeway with time by car, on foot or by transit.', 'Una ruta brillante por el puente con el tiempo en auto, a pie o en transporte.', 'Uma rota brilhante pela ponte com o tempo de carro, a pé ou de transporte.']),
     ('09-qr', ['QR code', 'Código QR', 'QR Code'], ['The code refreshes on a timer; amount, place and cashback sit below it.', 'El código se renueva con un temporizador; monto, lugar y cashback van debajo.', 'O código renova com um temporizador; valor, local e cashback ficam abaixo.']),
     ('10-code', ['Confirmation', 'Confirmación', 'Confirmação'], ['Six slots and a large keypad. A wrong code explains itself.', 'Seis espacios y un teclado grande. Un código incorrecto se explica solo.', 'Seis espaços e um teclado grande. Um código errado se explica sozinho.']),
     ('11-done', ['Cash in hand', 'Efectivo en mano', 'Dinheiro em mãos'], ['The ticket shows amount, place, time, fee and cashback earned.', 'El boleto muestra monto, lugar, hora, comisión y cashback ganado.', 'O bilhete mostra valor, local, hora, taxa e cashback ganho.']),
     ('12-receipts', ['Receipts', 'Recibos', 'Recibos'], ['Thirty-day totals, filters and every withdrawal grouped by day.', 'Totales de 30 días, filtros y cada retiro agrupado por día.', 'Totais de 30 dias, filtros e cada saque agrupado por dia.']),
     ('13-rewards', ['Cashback', 'Cashback', 'Cashback'], ['Balance ready to use, where new cashback goes, boosted places and tier progress.', 'Saldo listo para usar, a dónde va el cashback nuevo, lugares destacados y nivel.', 'Saldo pronto para usar, para onde vai o cashback novo, locais em destaque e nível.']),
     ('14-account', ['Account', 'Cuenta', 'Conta'], ['Card on file, three limits with meters, language, security and favorites.', 'Tarjeta registrada, tres límites con medidor, idioma, seguridad y favoritos.', 'Cartão cadastrado, três limites com medidor, idioma, segurança e favoritos.'])]
JUMPS = ['home', 'places', 'amount', 'route', 'rewards', 'receipts']
SW = [('#0F0724', '#0F0724'), ('#1A0F3A', '#1A0F3A'), ('linear-gradient(135deg,#FF2E97,#FF8A3D)', 'Pink → Orange'), ('#1BE7FF', '#1BE7FF'), ('#8B5CFF', '#8B5CFF'), ('#FFD23F', '#FFD23F')]

e = lambda k: html.escape(C[k][0], quote=False)
k = lambda key, tag='span', cls='', extra='': f'<{tag}{(" class=" + chr(34) + cls + chr(34)) if cls else ""} data-k="{key}"{extra}>{e(key)}</{tag}>'
jump = ''.join(f'<button data-go="{g}"><span class="n">{i:02d}</span><span><b data-k="j{i}">{e("j%d" % i)}</b><small data-k="j{i}s">{e("j%ds" % i)}</small></span></button>'
               for i, g in enumerate(JUMPS, 1))
thumbs = ''.join(f'<button class="th{" on" if i == 0 else ""}" data-i="{i}"><img src="{R}thumbs/{n}.jpg" alt="" loading="lazy"><span>{i + 1:02d}</span></button>' for i, (n, _, _) in enumerate(S))
decisions = ''.join(f'<div><span class="num">{i:02d}</span><h3 data-k="d{i}h">{e("d%dh" % i)}</h3><p data-k="d{i}">{e("d%d" % i)}</p></div>' for i in range(1, 7))
sw = ''.join(f'<div><i style="background:{c}"></i><span>{n}</span></div>' for c, n in SW)

page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e('title')}</title>
<meta name="description" content="Money Rescue is a cash pickup app concept for Miami in a Vice City look: balance and limits, partner search with favorites, cashback, QR pickup and receipts. Wireframes, design and a working prototype.">
<meta property="og:title" content="Money Rescue — Cash pickup app case study"><meta property="og:description" content="Cash in hand from partner stores between Brickell and South Beach: dashboard, limits, search, cashback, QR pickup and receipts."><meta property="og:image" content="{R}cover.jpg">
<link rel="canonical" href="https://www.wendelfreitas.com/money-rescue/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{{--bg:#080808;--panel:#111;--line:#232323;--ink:#f4f4f1;--mute:#9a9a94;--lime:#c8f135;--blue:#194DED}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}button{{font:inherit;color:inherit;cursor:pointer}}.wrap{{max-width:1120px;margin:0 auto;padding:0 24px}}
:focus-visible{{outline:2px solid var(--lime);outline-offset:3px}}
header{{position:sticky;top:0;z-index:5;background:rgba(8,8,8,.86);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}}
header .wrap{{display:flex;align-items:center;gap:22px;min-height:64px}}
.logo{{font:800 22px Syne,sans-serif;text-decoration:none;letter-spacing:-.02em}}.logo span{{color:var(--lime)}}
nav{{display:flex;gap:22px;margin-left:auto;flex-wrap:wrap;align-items:center}}nav a{{font:500 12px 'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase;text-decoration:none;color:var(--mute)}}nav a:hover,nav a[aria-current]{{color:var(--ink)}}
.cta{{background:var(--lime);color:#080808!important;padding:10px 16px;border-radius:6px;font:600 13px Inter,sans-serif!important;letter-spacing:0!important;text-transform:none!important}}
.ov{{position:fixed;inset:0;z-index:60;background:rgba(4,2,10,.9);backdrop-filter:blur(8px);display:flex;flex-direction:column;align-items:center}}.ov[hidden]{{display:none}}
.ovbar{{width:100%;max-width:430px;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 14px;font:500 11px 'JetBrains Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
.ovbar button{{border:1px solid #3a3a3a;border-radius:6px;background:none;padding:8px 12px;font:600 13px Inter,sans-serif;letter-spacing:0;text-transform:none;color:var(--ink)}}.ovbar button:hover{{border-color:var(--lime);color:var(--lime)}}
.ov iframe{{flex:1;min-height:0;width:100%;max-width:430px;border:0;background:#0F0724}}
@media(min-width:560px){{.ov iframe{{max-height:880px;border-radius:36px;border:1px solid #4A2C8F;margin-bottom:18px;box-shadow:0 30px 120px rgba(255,46,151,.3)}}}}
.mopen{{display:none;margin-top:20px;width:100%;text-align:center}}
.eyebrow{{font:500 12px 'JetBrains Mono',monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--lime);margin:0 0 10px}}
h1{{font:800 clamp(38px,10vw,84px)/1 Syne,sans-serif;letter-spacing:-.03em;margin:14px 0 20px;text-wrap:balance}}h1 em{{font-style:normal;color:var(--lime)}}
h2{{font:700 clamp(26px,3.6vw,38px)/1.1 Syne,sans-serif;letter-spacing:-.02em;margin:0 0 18px;text-wrap:balance}}
.hero{{padding:72px 0 40px}}.lede{{max-width:660px;color:#c9c9c3;font-size:19px}}
.back{{font:500 12px 'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--mute);text-decoration:none}}
.btns{{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}}.btn{{display:inline-block;padding:13px 20px;border-radius:6px;border:1px solid #3a3a3a;text-decoration:none;font-weight:600;font-size:15px;background:none}}.btn.p{{background:var(--lime);color:#080808;border-color:var(--lime)}}
.cover{{margin-top:44px;border-radius:14px;overflow:hidden;border:1px solid var(--line)}}.cover img{{display:block;width:100%;height:auto}}
.facts{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:10px;overflow:hidden;margin:24px 0 0}}
.facts div{{background:var(--panel);padding:22px}}.facts b{{display:block;font:800 34px Syne,sans-serif;color:var(--lime);letter-spacing:-.02em}}.facts span{{font:500 11px 'JetBrains Mono',monospace;letter-spacing:.12em;text-transform:uppercase;color:var(--mute)}}
section{{padding:64px 0;border-top:1px solid var(--line)}}
.two{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px}}.two p{{margin:0 0 16px;color:#c9c9c3}}
.play{{display:grid;grid-template-columns:minmax(0,1fr) 410px;gap:56px;align-items:center}}
.device{{width:410px;height:864px;border-radius:52px;background:#090314;padding:10px;box-shadow:0 0 0 1px #4A2C8F,0 40px 120px rgba(255,46,151,.25)}}
.device iframe{{width:390px;height:844px;border:0;border-radius:44px;display:block;background:#0F0724}}
.jump{{display:flex;flex-direction:column;gap:8px;margin-top:22px}}
.jump button{{display:flex;align-items:center;gap:14px;text-align:left;padding:14px 16px;border-radius:10px;background:var(--panel);border:1px solid var(--line);transition:.15s}}
.jump button:hover,.jump button.on{{border-color:var(--lime)}}.jump b{{font:700 15px Syne,sans-serif;display:block}}.jump small{{color:var(--mute);font-size:13.5px}}
.jump .n{{font:500 12px 'JetBrains Mono',monospace;color:var(--lime);min-width:22px}}
.note{{font:500 11px 'JetBrains Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-top:16px}}
.gal{{display:grid;grid-template-columns:360px minmax(0,1fr);gap:48px;align-items:start;margin-top:28px}}
.stage img{{width:100%;display:block;border-radius:34px;border:1px solid #2a2a2a;aspect-ratio:390/844;object-fit:cover;background:#0F0724}}
.cap b{{font:800 30px Syne,sans-serif;display:block;letter-spacing:-.02em;margin-bottom:6px}}.cap p{{color:#c9c9c3;margin:0 0 26px;max-width:520px;min-height:54px}}
.cap .ctr{{font:500 12px 'JetBrains Mono',monospace;color:var(--lime);letter-spacing:.12em}}
.thumbs{{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px}}
.th{{background:none;border:0;padding:0;text-align:left}}.th img{{width:100%;display:block;border-radius:12px;border:2px solid #222;aspect-ratio:240/519;object-fit:cover;transition:.15s;opacity:.6;background:#0F0724}}
.th span{{display:block;font:500 11px 'JetBrains Mono',monospace;letter-spacing:.08em;color:var(--mute);margin-top:6px}}
.th:hover img{{opacity:1}}.th.on img{{border-color:var(--lime);opacity:1}}.th.on span{{color:var(--ink)}}
.arrows{{display:flex;gap:8px;margin-bottom:22px}}.arrows button{{width:44px;height:44px;border-radius:50%;border:1px solid #3a3a3a;background:none;font-size:18px}}.arrows button:hover{{border-color:var(--lime);color:var(--lime)}}
.boards{{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:8px}}.boards figure{{margin:0}}.boards a{{display:block;height:340px;overflow:hidden;border-radius:10px;border:1px solid var(--line)}}.boards img{{display:block;width:100%}}
.boards figcaption{{font:500 11px 'JetBrains Mono',monospace;letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-top:10px}}
.list{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:10px;overflow:hidden;margin-top:28px}}
.list div{{background:var(--panel);padding:24px}}.list h3{{font:700 18px Syne,sans-serif;margin:8px 0 6px}}.list p{{margin:0;color:var(--mute);font-size:15px}}.num{{font:500 12px 'JetBrains Mono',monospace;color:var(--lime)}}
.sw{{display:flex;gap:10px;flex-wrap:wrap;margin:22px 0}}.sw div{{width:92px}}.sw i{{display:block;height:56px;border-radius:8px;border:1px solid #2a2a2a}}.sw span{{font:500 11px 'JetBrains Mono',monospace;color:var(--mute);display:block;margin-top:6px}}
.tags{{display:flex;flex-wrap:wrap;gap:8px}}.tags span{{font:500 12px 'JetBrains Mono',monospace;border:1px solid #333;border-radius:999px;padding:7px 12px;color:#c9c9c3}}
footer{{border-top:1px solid var(--line);padding:36px 0 56px;color:var(--mute);font-size:14px}}footer .wrap{{display:flex;gap:18px;flex-wrap:wrap;justify-content:space-between}}
@media(max-width:979px){{.play{{grid-template-columns:1fr}}.device{{display:none}}.mopen{{display:block}}#full{{display:none}}.gal{{grid-template-columns:1fr}}.stage{{max-width:340px;margin:0 auto}}.list{{grid-template-columns:1fr 1fr}}}}
@media(max-width:820px){{.two{{grid-template-columns:1fr;gap:20px}}.facts{{grid-template-columns:repeat(2,minmax(0,1fr))}}.list{{grid-template-columns:1fr}}.hide-m{{display:none}}.hero{{padding:44px 0 28px}}section{{padding:44px 0}}.thumbs{{gap:8px}}.boards a{{height:220px}}}}
@media(max-width:450px){{nav .cta{{padding:9px 12px}}}}
</style></head><body>
<header><div class="wrap"><a class="logo" href="/">W<span>F</span></a><nav><a class="hide-m" href="/">Home</a><a class="hide-m" href="/services">Services</a><a href="/cases" aria-current="page">Cases</a><a class="hide-m" href="/about">About</a><a class="cta" href="/contact">Get Free Audit →</a></nav></div></header>
<main>
<div class="wrap hero">
<a class="back" href="/cases" data-k="back">{e('back')}</a>
<p class="eyebrow" style="margin-top:28px" data-k="eyebrow">{e('eyebrow')}</p>
<h1>Money <em>Rescue</em></h1>
<p class="lede" data-k="lede">{e('lede')}</p>
<div class="btns"><a class="btn p" href="#try" data-k="b1">{e('b1')}</a><button class="btn" id="full" data-k="b2">{e('b2')}</button><a class="btn" href="https://github.com/wendel-crypto/money-rescue" target="_blank" rel="noopener" data-k="b3">{e('b3')}</a></div>
<div class="cover"><img src="{R}cover.jpg" alt="Money Rescue dashboard, place details, route and cashback screens" width="1600" height="1000"></div>
<div class="facts"><div><b>14</b>{k('f1')}</div><div><b>7</b>{k('f2')}</div><div><b>3</b>{k('f3')}</div><div><b>1</b>{k('f4')}</div></div>
</div>
<section><div class="wrap two"><div>{k('pe','p','eyebrow')}{k('ph','h2')}</div><div>{k('p1','p')}{k('p2','p')}{k('p3','p')}</div></div></section>

<section id="try"><div class="wrap play"><div>
{k('te','p','eyebrow')}{k('th','h2')}
<p style="color:#c9c9c3;max-width:520px" data-k="tp">{e('tp')}</p>
<div class="jump" id="jump">{jump}</div>
<button class="btn p mopen" id="openm" data-k="open">{e('open')}</button>
{k('note','p','note')}
</div>
<div class="device"><iframe id="app" title="Money Rescue interactive prototype"></iframe></div>
</div></section>

<section><div class="wrap">{k('se','p','eyebrow')}{k('sh','h2')}
<div class="gal"><div class="stage"><img id="stageImg" src="{R}screens/{S[0][0]}.jpg" alt=""></div>
<div><div class="arrows"><button id="prev" aria-label="Previous screen">←</button><button id="next" aria-label="Next screen">→</button></div>
<div class="cap"><span class="ctr" id="ctr">01 / 14</span><b id="capT"></b><p id="capP"></p></div>
<div class="thumbs" id="thumbs">{thumbs}</div></div></div></div></section>

<section><div class="wrap two"><div>{k('xe','p','eyebrow')}{k('xh','h2')}</div><div>{k('x1','p')}{k('x2','p')}
<div class="boards"><figure><a href="{R}wireframes.jpg" target="_blank" rel="noopener"><img src="{R}wireframes.jpg" alt="Board of ten low-fidelity wireframes" loading="lazy"></a>{k('w1','figcaption')}</figure><figure><a href="{R}high-fidelity.jpg" target="_blank" rel="noopener"><img src="{R}high-fidelity.jpg" alt="Board of twelve high-fidelity frames" loading="lazy"></a>{k('w2','figcaption')}</figure></div></div></div></section>

<section><div class="wrap">{k('de','p','eyebrow')}{k('dh','h2')}<div class="list">{decisions}</div></div></section>

<section><div class="wrap two"><div>{k('ye','p','eyebrow')}{k('yh','h2')}</div><div>{k('y1','p')}<div class="sw">{sw}</div>{k('y2','p')}</div></div></section>

<section><div class="wrap two"><div>{k('re','p','eyebrow')}{k('rh','h2')}</div><div>{k('r1','p')}{k('r2','p')}
<div class="tags" style="margin-top:22px"><span>Product concept</span><span>UX / UI</span><span>Figma</span><span>Fintech</span><span>Prototyping</span><span>HTML · CSS · JS</span><span>EN · ES · PT</span><span>Claude</span></div></div></div></section>

<section><div class="wrap" style="text-align:center">{k('fh','h2')}<p style="color:var(--mute);max-width:540px;margin:0 auto 24px" data-k="fp">{e('fp')}</p><a class="btn p" href="/contact" data-k="fb">{e('fb')}</a></div></section>
</main>
<div class="ov" id="ov" hidden role="dialog" aria-modal="true" aria-label="Money Rescue live prototype"><div class="ovbar"><span data-k="ovt">{e('ovt')}</span><button id="ovx" data-k="close">{e('close')}</button></div><iframe id="ovf" title="Money Rescue interactive prototype"></iframe></div>
<footer><div class="wrap"><span>© 2026 Wendel Freitas · Miami</span><span><a href="/cases" data-k="all">{e('all')}</a> · <a href="https://linkedin.com/in/wendel-de-freitas">LinkedIn</a> · <a href="https://github.com/wendel-crypto">GitHub</a></span></div></footer>
<script>
const C={json.dumps(C, ensure_ascii=False)},S={json.dumps([[R + 'screens/' + n + '.jpg', t, p] for n, t, p in S], ensure_ascii=False)},LG=['en','es','pt'];
const APP='/money-rescue/app/?embed';
/* Language is owned by the shared site script (/wf-site.vN.js): it keeps 'wf-lang' and sets <html lang>. This page only follows it. */
const LI=()=>{{let l=document.documentElement.lang||'en';try{{if(!window.__wfSite)l=localStorage.getItem('wf-lang')||l}}catch(e){{}}l=l.slice(0,2);return l==='es'?1:l==='pt'?2:0}};
let li=LI(),cur=0;
const img=document.getElementById('stageImg'),T=document.getElementById('capT'),P=document.getElementById('capP'),N=document.getElementById('ctr'),th=[...document.querySelectorAll('.th')];
const fr=document.getElementById('app'),ov=document.getElementById('ov'),ovf=document.getElementById('ovf'),desk=matchMedia('(min-width:980px)');
const send=(f,m)=>{{try{{f.contentWindow.postMessage(m,'*')}}catch(e){{}}}};
function show(i){{cur=(i+S.length)%S.length;img.src=S[cur][0];img.alt=S[cur][1][li];T.textContent=S[cur][1][li];P.textContent=S[cur][2][li];N.textContent=String(cur+1).padStart(2,'0')+' / '+S.length;th.forEach((t,k)=>{{t.classList.toggle('on',k===cur);t.setAttribute('aria-label',S[k][1][li])}})}}
function applyLang(){{li=LI();document.title=C.title[li];document.querySelectorAll('[data-k]').forEach(n=>{{const v=C[n.dataset.k][li];if(n.textContent!==v)n.textContent=v}});show(cur);[fr,ovf].forEach(f=>f.getAttribute('src')&&send(f,{{mr:'lang',v:LG[li]}}))}}
function loadDesk(){{if(desk.matches&&!fr.getAttribute('src'))fr.src=APP+'&lang='+LG[li]}}
function openOv(go){{if(!ovf.getAttribute('src'))ovf.src=APP+'&lang='+LG[li]+(go?'&screen='+go:'');else if(go)send(ovf,{{mr:'go',v:go}});ov.hidden=false;document.body.style.overflow='hidden';document.getElementById('ovx').focus()}}
function closeOv(){{ov.hidden=true;document.body.style.overflow=''}}
[fr,ovf].forEach(f=>f.addEventListener('load',()=>send(f,{{mr:'lang',v:LG[li]}})));
document.getElementById('full').onclick=()=>openOv();document.getElementById('openm').onclick=()=>openOv();document.getElementById('ovx').onclick=closeOv;
ov.addEventListener('click',e=>{{if(e.target===ov)closeOv()}});
th.forEach(t=>t.onclick=()=>show(+t.dataset.i));document.getElementById('prev').onclick=()=>show(cur-1);document.getElementById('next').onclick=()=>show(cur+1);
document.addEventListener('keydown',e=>{{if(!ov.hidden){{if(e.key==='Escape')closeOv();return}}if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)}});
document.querySelectorAll('#jump button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('#jump button').forEach(x=>x.classList.toggle('on',x===b));if(desk.matches){{loadDesk();send(fr,{{mr:'go',v:b.dataset.go}})}}else openOv(b.dataset.go)}});
const io='IntersectionObserver' in window?new IntersectionObserver(e=>{{if(e.some(x=>x.isIntersecting)){{loadDesk();io.disconnect()}}}},{{rootMargin:'600px'}}):null;io?io.observe(document.getElementById('try')):loadDesk();desk.addEventListener('change',()=>{{if(desk.matches)closeOv();loadDesk()}});
new MutationObserver(applyLang).observe(document.documentElement,{{attributes:true,attributeFilter:['lang']}});
S.forEach(s=>{{new Image().src=s[0]}});applyLang();
</script>
<script src="/wf-site.v13.js" defer></script>
</body></html>
'''
(root / 'site').mkdir(exist_ok=True)
(root / 'site' / 'case-page.html').write_text(page, encoding='utf-8')
print('site/case-page.html', len(page), 'bytes')
