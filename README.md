# Publicador do Mestre Corvo

Publica os Reels do @omestrecorvo_ pela API oficial do Instagram. Codigo aberto (MIT; a licenca vale para o codigo, nao para os videos).

## Preparar (uma vez, no computador)

1. **Instagram:** deixe o @omestrecorvo_ publico e como conta profissional (Criador de conteudo).
2. **App:** em developers.facebook.com/apps, toque em **Create App**. Caso de uso: **Manage messaging & content on Instagram**. Escolha ou crie um portfolio empresarial. Deixe o app em modo de desenvolvimento.
3. **Conta no portfolio:** no Meta Business Suite, Settings > Business settings > Accounts > Instagram accounts > **Add**. Entre com o @omestrecorvo_.
4. **Configuracao:** no app, Use cases > Customize > **API setup with Unified login** > **Create new configuration** > **Create from template**. Precisa incluir `instagram_basic` e `instagram_content_publish`.
5. **Testador:** em Generate access tokens, **Add account**, papel **Instagram Tester**, usuario `omestrecorvo_`. Aceite o convite em instagram.com (site, nao app): Settings > Website permissions > Apps and websites > Tester invites.
6. **Chave:** volte, atualize a pagina e toque em **Generate token**. Ela aparece uma vez so.
7. **GitHub:** Settings > Secrets and variables > Actions > New repository secret. Nome: `IG_TOKEN`. Valor: a chave.

Nunca coloque a chave em arquivo, conversa ou print. Os nomes dos menus da Meta podem mudar.

## Publicar

1. Abra **Actions > Publicar no Instagram > Run workflow**.
2. Escolha o video e rode em **testar**. O Instagram confere tudo e nada e publicado.
3. Deu certo? Rode de novo em **publicar**.

Ele so publica no @omestrecorvo_, nao repete um post com a mesma legenda e marca o aviso de conteudo feito com IA.

## Cuidados

- O repositorio precisa ser publico, porque o Instagram baixa o video por link. Quem achar o link ve o video antes da estreia.
- A validade da chave segue a configuracao do app (no modelo padrao, nao vence). Se parar de funcionar, gere outra e troque o segredo `IG_TOKEN`.
