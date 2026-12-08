# Fundamentos de segurança

## Conceitos

- **Ativo:** o que tem valor e precisa de proteção (dados, sistema, servidor).
- **Vulnerabilidade:** uma fraqueza. Ex.: SQL montado juntando texto digitado.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Ex.: um atacante na internet.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago causado.

## Tríade CIA

- **Confidencialidade:** só quem pode, vê.
- **Integridade:** os dados não são alterados indevidamente.
- **Disponibilidade:** o serviço está de pé quando é preciso.

## Como classificar o risco

**Impacto**
- Baixo: incômodo, sem dado sensível, recuperação simples.
- Médio: afeta parte dos dados ou usuários.
- Alto: expõe dados sensíveis, dá controle do sistema ou derruba o serviço.

**Probabilidade**
- Baixa: exige acesso privilegiado ou condições raras.
- Média: exige acesso autenticado, rede interna ou algum conhecimento do alvo.
- Alta: exposto na internet, sem autenticação e fácil de explorar.

**Severidade**

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| Alto | Média | Alta | Crítica |
| Médio | Baixa | Média | Alta |
| Baixo | Baixa | Baixa | Média |

Em laboratório com dados falsos, classifique o cenário atual e diga o que mudaria se fosse produção.

Esta matriz é uma simplificação didática. No mercado também se usa o CVSS (https://www.first.org/cvss/).

## Boas práticas

- Validar a entrada e usar consultas parametrizadas.
- Menor privilégio para usuários, serviços e banco.
- Guardar senhas com hash próprio para senhas (Argon2, bcrypt, scrypt).
- Não deixar segredos no código nem no Git.
- Manter sistema e dependências atualizados.
- Expor só as portas necessárias e usar firewall.
- Usar autenticação forte (chaves SSH, MFA).
- Registrar eventos, sem gravar senhas, e ter backup testado.

## Referências

- MITRE ATT&CK: https://attack.mitre.org
- OWASP Top 10: https://owasp.org/www-project-top-ten/
