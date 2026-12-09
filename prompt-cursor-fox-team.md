# Prompt para Cursor | Fox Team Hail Dent Repair

Atue como designer de interfaces e desenvolvedor front-end sênior. Implemente uma landing page de **uma única página**, em **inglês americano**, para **Fox Team Hail Dent Repair**, de **Elvis Martins**. O objetivo é transformar visitas em pedidos de avaliação para veículos com danos de granizo e amassados do dia a dia. Trabalhe com os arquivos anexados ao projeto e entregue o site executável.

## Dados oficiais do cartão

| Dado | Valor |
| --- | --- |
| Marca | Fox Team Hail Dent Repair |
| Contato | Elvis Martins |
| Telefone | (305) 613-2550 |
| Ligação | `tel:+13056132550` |
| SMS | `sms:+13056132550` |
| E-mail | `contact@foxteamhailrepair.com` |
| Domínio informado | `https://www.foxteamhailrepair.com/` |
| Instagram | `https://www.instagram.com/foxteam.hailrepair/` |
| Crédito obrigatório no rodapé | Produzida com 💚 por CAMALY, com CAMALY apontando para `https://camaly.com.br/` |

Use **Paintless Dent Repair (PDR)**, a nomenclatura correta que aparece no cartão. Os dois serviços são **Hail Damage Repair** e **Door Dings & Minor Dent Repair**. O DDD não comprova cidade ou área de atendimento. Use “Contact us to confirm service availability in your area”. Omitir endereço, horários, avaliações, certificações, garantias, preços, atendimento móvel, parcerias com seguradoras e prazos enquanto esses dados não estiverem confirmados.

## Referência e direção visual

Use [Rise PDR](https://risepdr.com/) como referência comercial para a hierarquia: chamada clara sobre granizo no primeiro bloco, serviços identificáveis, processo explicado e acesso rápido ao telefone. Crie composição, textos e interações próprios da Fox Team.

A direção visual vem das **linhas refletidas da luminária de inspeção PDR** nas fotos. Use um hero assimétrico com título grande à esquerda e recorte fotográfico amplo à direita. Faça a transição da foto para o fundo preto com gradiente e uma diagonal discreta. Use uma linha laranja fina como indicador interativo no antes/depois e detalhes de prata escovada em bordas e superfícies. Alterne a composição entre hero escuro, serviços em painéis horizontais, galeria escura e processo em fundo prata claro.

- Preto carvão `#0B0D10`, grafite `#171A1F`, laranja `#FF6A2B`, prata `#BCC3CC` e branco frio `#F4F6F8`.
- Use texto preto nos botões laranja e confira contraste dos textos e estados de foco.
- Tipografia sugerida: Barlow Condensed 700–800 para títulos e Inter para leitura, com fontes de sistema como fallback.
- Use **Bootstrap Icons** reais: `bi-cloud-hail`, `bi-car-front`, `bi-telephone`, `bi-chat-dots`, `bi-envelope`, `bi-camera`, `bi-instagram`, `bi-menu-button-wide`, `bi-chevron-down` e `bi-chevron-bar-expand` ou um ícone de comparação disponível. Ícones decorativos devem ter `aria-hidden="true"`. Toda ação precisa de rótulo acessível.
- Limite animações a transições breves e respeite `prefers-reduced-motion`. Preserve as fotos e a leitura em celulares.

## Tratamento dos materiais fornecidos

| Arquivo ou início do nome | Uso |
| --- | --- |
| `376af8f9…jpg` | Frente do cartão. Extraia a raposa, “FOX TEAM” e “HAIL DENT REPAIR”. Corrija a perspectiva, remova o fundo do cartão e preserve o desenho original. Gere uma versão transparente com texto claro para o fundo escuro. Use a raposa como favicon. |
| `24e6a0a4…jpg` | Verso do cartão. Fonte para os dados comerciais. Evite exibir a foto inteira e o QR code na página. |
| `ba862ea4…webp` e `2e248b85…webp` | Painel junto ao arco da roda, respectivamente com amassado visível e com reflexos mais uniformes. |
| `96d84338…webp` e `7ac44fec…webp` | Painel escuro junto à maçaneta, respectivamente com amassado e com o contorno mais uniforme. Use a primeira no hero se o recorte ficar forte. |
| `328dd478…webp` e `7a56fbc4…webp` | Porta prata, respectivamente com amassado visível e com superfície mais uniforme. Priorize esse par no comparador principal. |

Confirme os pares visualmente com base na maçaneta, nas junções da carroceria e nos reflexos. Ajuste posição e corte por foto para manter a mesma área em evidência. Se um par divergir muito em perspectiva, mostre as duas imagens lado a lado com legendas. Identifique os painéis pelo que se vê na imagem, sem atribuir uma causa ao amassado. Use todas as seis fotos, com textos alternativos que descrevam o painel e o estado da superfície. Preserve as originais e gere arquivos WebP otimizados, com dimensões explícitas. Nenhuma imagem genérica é necessária.

## Estrutura da página e copy

### 1. Navbar fixa — topo

Logo à esquerda apontando para `#home`. Menu com **Services** (`#services`), **Before & After** (`#results`), **How It Works** (`#process`), **FAQ** (`#faq`) e botão laranja **Request an Estimate** (`#estimate`). No celular, use botão de menu com `aria-expanded` atualizado e fechamento ao escolher uma seção ou pressionar Escape. Configure o deslocamento de rolagem para que o cabeçalho fixo não esconda títulos. Inclua link “Skip to content”.

### 2. Hero — `#home`

- Identificação acima do título: **PAINTLESS DENT REPAIR**
- H1: **Hail damage? Door ding? Let’s take a closer look.**
- Texto: **Fox Team repairs hail dents and everyday dings. For suitable dents, paintless dent repair reshapes the panel while preserving your vehicle’s original finish.**
- CTA primário: **Request an Estimate** → `#estimate`.
- CTA secundário: **Call (305) 613-2550** → telefone.
- Imagem com foco no painel real e nas linhas da luz de inspeção. Carregue a foto principal com prioridade.

### 3. Serviços e técnica — `#services`

**Hail Damage Repair** — “Hail can leave clusters of dents across the hood, roof and trunk. We inspect the affected panels and determine whether paintless dent repair is suitable.”

**Door Dings & Minor Dent Repair** — “Tight parking spots, shopping carts and everyday bumps can leave dents in doors and fenders. We assess the dent and surrounding paint to recommend the right approach.”

**How paintless dent repair works** — “PDR reshapes suitable metal panels using specialized tools. Inspection lighting makes shallow dents and changes in the panel’s contour easier to see. We check paint condition, dent depth, location and access before recommending PDR.”

Use dois painéis visualmente distintos e um bloco editorial curto para explicar a técnica. Inclua CTA para a avaliação.

### 4. Resultados reais — `#results`

**See the difference in the reflection.**

Use a porta prata em um comparador interativo com rótulos **Before** e **After** visíveis. Empregue `input type="range"` rotulado, operável por teclado, toque e mouse, com valor inicial de 50%. O deslocamento deve revelar a segunda imagem sem redimensionar a primeira. Mostre os outros dois pares em cartões fotográficos com estado anterior e posterior visíveis, ou em um seletor acessível que atualize as imagens e legendas do mesmo comparador. A página precisa continuar mostrando evidências visuais quando JavaScript estiver indisponível.

Texto de apoio: **Follow the light lines across each panel to see how the surface changes after repair.**

### 5. Processo — `#process`

1. **Share photos of the damage.** “Tell us your vehicle’s year, make and model, and send a wide shot and a close-up of the dent.”
2. **Get the damage assessed.** “We review the affected area and let you know whether an in-person inspection is needed to confirm repairability and pricing.”
3. **Plan your repair.** “If PDR is suitable, we discuss the estimate and scheduling with you.”

### 6. FAQ — `#faq`

Use acordeão acessível ou `details/summary`, com foco visível.

- **What is paintless dent repair?** “PDR reshapes suitable metal panels while preserving the existing paint finish.”
- **Can hail dents be repaired without repainting?** “Many hail dents are candidates for PDR. Suitability depends on the severity of the damage, paint condition and access to each panel.”
- **What if the paint is chipped or cracked?** “Damaged paint may require a different repair approach. Share photos so we can assess the panel.”
- **What affects the cost of dent repair?** “Pricing depends on factors such as the number, size and location of dents, panel access and paint condition.”
- **How long will my repair take?** “Timing depends on the extent of the damage and the affected panels. Ask about scheduling during your assessment.”
- **What photos should I send?** “Send a wide photo of the affected panel and a few close-ups taken from different angles. Include your vehicle year, make and model.”

### 7. Solicitação de orçamento — `#estimate`

**Show us the dent. Let’s talk repair.**

“Share a few photos and your vehicle details with Elvis Martins so Fox Team can assess the damage.”

- **Call Fox Team** → ligação.
- **Text Us Photos** → aplicativo de SMS. Disponibilize a instrução para anexar fotos manualmente.
- **Email Your Photos** → `mailto:contact@foxteamhailrepair.com?subject=Dent%20Repair%20Estimate`.
- Se implementar um formulário, use **Name**, **Vehicle Year / Make / Model**, **Damage Type** (Hail Damage, Door Ding / Minor Dent, Not Sure), **ZIP Code** e **Damage Details**. O botão deve se chamar **Open Email Draft** e abrir o cliente de e-mail com os dados codificados no corpo. Informe que as fotos são anexadas no aplicativo e que o visitante precisa enviar o rascunho. Evite campos de upload e confirmações falsas de envio. Mantenha telefone, SMS e e-mail acessíveis sem formulário.

### 8. Rodapé

Logo completa, resumo “Hail damage and paintless dent repair for everyday dings”, âncoras internas, telefone clicável, e-mail, link do Instagram com o perfil visível, contato **Elvis Martins** e copyright com o ano atual. Última linha: **Produzida com 💚 por [CAMALY](https://camaly.com.br/)**.

## Implementação e entrega

1. Inspecione o projeto e mantenha a stack existente quando fizer sentido. Em pasta vazia, prefira Vite com HTML, CSS e JavaScript simples. Instale `bootstrap-icons` e importe o pacote localmente.
2. Centralize dados comerciais. Use HTML semântico, apenas um H1, âncoras estáveis, navegação por teclado, foco visível, áreas de toque adequadas e contraste WCAG AA. Em telas pequenas, mantenha os CTAs acessíveis sem tapar o conteúdo.
3. Inclua `lang="en-US"`, favicon, metadados Open Graph com foto real e título **Hail Damage & Paintless Dent Repair | Fox Team**. Use descrição **Fox Team provides paintless dent repair for hail damage, door dings and minor dents. Contact Elvis Martins to request an estimate.** Configure URL canônica quando o domínio de produção estiver confirmado.
4. Valide visualmente em 360, 768 e 1440 px. Teste navegação por âncoras, menu mobile, comparador com mouse, toque e teclado, FAQ e destinos de telefone, SMS, e-mail, Instagram e Camaly. Confirme que todas as imagens carregam e que não há rolagem horizontal.
5. Execute o build de produção. Ao concluir, informe o comando para abrir o site no Cursor e o comando de build. Entregue os arquivos implementados e as imagens tratadas. Publique somente mediante instrução do responsável pelo projeto.
