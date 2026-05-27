from datetime import datetime

from loguru import logger

from app.domain.models import SupportArticle
from app.infrastructure.sqlite_repository import SQLiteRepository

ARTICLES: list[SupportArticle] = [
    SupportArticle(
        id=1,
        titulo="ORA-01017: invalid username/password; logon denied",
        conteudo=(
            "Erro ORA-01017 ocorre quando as credenciais fornecidas para o banco Oracle são inválidas. "
            "Causas comuns: senha expirada, usuário bloqueado, CASE SENSITIVE ativado no Oracle 11g+. "
            "Solução: verificar se o usuário existe com SELECT username, account_status FROM dba_users WHERE username = 'SEU_USUARIO'; "
            "Desbloquear conta: ALTER USER seu_usuario ACCOUNT UNLOCK; "
            "Resetar senha: ALTER USER seu_usuario IDENTIFIED BY nova_senha; "
            "Verificar parâmetro SEC_CASE_SENSITIVE_LOGON: SHOW PARAMETER SEC_CASE_SENSITIVE_LOGON;"
        ),
        categoria="Banco de Dados",
        data_atualizacao=datetime(2026, 1, 10),
    ),
    SupportArticle(
        id=2,
        titulo="SQLSTATE 42000: Syntax error or access violation",
        conteudo=(
            "SQLSTATE 42000 indica erro de sintaxe SQL ou violação de permissão de acesso. "
            "Para identificar o problema: verificar a query com EXPLAIN PLAN; checar permissões com SHOW GRANTS FOR usuario@host; "
            "Causas: objeto não existe, permissão ausente, sintaxe incorreta para a versão do banco. "
            "Solução de permissão: GRANT SELECT ON schema.tabela TO usuario@host; FLUSH PRIVILEGES; "
            "Para MySQL: verificar se o banco está especificado corretamente no connection string."
        ),
        categoria="Banco de Dados",
        data_atualizacao=datetime(2026, 1, 15),
    ),
    SupportArticle(
        id=3,
        titulo="Connection refused - errno 111 ao conectar no PostgreSQL",
        conteudo=(
            "Erro errno 111 (Connection refused) ao tentar conectar no PostgreSQL indica que o serviço não está aceitando conexões. "
            "Diagnóstico: verificar se o serviço está rodando: sudo systemctl status postgresql; "
            "Verificar porta: ss -tlnp | grep 5432; "
            "Verificar pg_hba.conf para permissões de acesso remoto; "
            "Verificar listen_addresses no postgresql.conf: deve ser '*' para aceitar conexões externas. "
            "Solução: sudo systemctl start postgresql; "
            "Editar postgresql.conf: listen_addresses = '*'; "
            "Adicionar regra em pg_hba.conf: host all all 0.0.0.0/0 md5; "
            "Reiniciar: sudo systemctl restart postgresql;"
        ),
        categoria="Banco de Dados",
        data_atualizacao=datetime(2026, 1, 20),
    ),
    SupportArticle(
        id=4,
        titulo="HTTP 503 Service Unavailable - API Gateway timeout",
        conteudo=(
            "HTTP 503 do API Gateway indica que o serviço backend está indisponível ou excedeu o timeout. "
            "Verificar logs do serviço: kubectl logs deployment/nome-do-servico -n namespace; "
            "Checar health check: curl -v http://servico/health; "
            "Causas comuns: serviço crashed, pool de conexões esgotado, timeout de integração. "
            "Solução imediata: kubectl rollout restart deployment/nome-do-servico; "
            "Verificar configuração de timeout no API Gateway (padrão AWS: 29s); "
            "Aumentar replicas: kubectl scale deployment/nome-do-servico --replicas=3; "
            "Monitorar: kubectl get pods -w -n namespace;"
        ),
        categoria="Rede",
        data_atualizacao=datetime(2026, 2, 5),
    ),
    SupportArticle(
        id=5,
        titulo="SSL_ERROR_RX_RECORD_TOO_LONG - erro de protocolo SSL/TLS",
        conteudo=(
            "SSL_ERROR_RX_RECORD_TOO_LONG ocorre quando o cliente tenta conexão SSL em uma porta que serve HTTP puro. "
            "Causa mais comum: conectar via HTTPS em um serviço que só aceita HTTP, ou vice-versa. "
            "Diagnóstico: openssl s_client -connect host:porta; "
            "Verificar se o servidor está configurado com certificado TLS: cat /etc/nginx/sites-available/site | grep ssl; "
            "Solução: verificar se a URL usa https:// quando o servidor tem TLS configurado; "
            "Configurar TLS no nginx: ssl_certificate /caminho/cert.pem; ssl_certificate_key /caminho/key.pem; "
            "Redirecionar HTTP para HTTPS: return 301 https://$host$request_uri;"
        ),
        categoria="Rede",
        data_atualizacao=datetime(2026, 2, 10),
    ),
    SupportArticle(
        id=6,
        titulo="Timeout de conexão entre microsserviços - Circuit Breaker aberto",
        conteudo=(
            "Circuit Breaker aberto indica que o número de falhas consecutivas excedeu o threshold configurado. "
            "Sintomas: mensagens 'Circuit breaker is OPEN', timeouts frequentes entre serviços. "
            "Diagnóstico: verificar métricas de latência e taxa de erro do serviço downstream; "
            "Analisar logs: grep 'circuit breaker' /var/log/app/*.log; "
            "Solução: identificar e corrigir o serviço problemático antes de fechar o circuit breaker; "
            "Ajustar configurações: timeout menor, retry com exponential backoff; "
            "Monitorar janela de half-open para recuperação automática; "
            "Implementar fallback para degradação graciosa do serviço."
        ),
        categoria="Rede",
        data_atualizacao=datetime(2026, 2, 15),
    ),
    SupportArticle(
        id=7,
        titulo="Erro de autenticação JWT - Token expirado ou inválido",
        conteudo=(
            "Erros JWT comuns: token expirado (exp claim), assinatura inválida, algoritmo incorreto. "
            "Diagnóstico: decodificar o token em jwt.io para verificar claims e expiração; "
            "Verificar alinhamento de relógio entre servidores (NTP): chronyc tracking; "
            "Causas: SECRET_KEY diferente entre serviços, algoritmo HS256 vs RS256 incorreto. "
            "Solução para token expirado: implementar refresh token flow; "
            "Verificar variável de ambiente JWT_SECRET em todos os serviços; "
            "Para RS256: verificar distribuição correta da chave pública; "
            "Aumentar margem de clock skew no validador: leeway=30 segundos."
        ),
        categoria="Autenticação",
        data_atualizacao=datetime(2026, 2, 20),
    ),
    SupportArticle(
        id=8,
        titulo="LDAP bind failed - Cannot contact LDAP server",
        conteudo=(
            "Falha no bind LDAP indica problema de conectividade ou credenciais de serviço incorretas. "
            "Diagnóstico: ldapsearch -x -H ldap://servidor:389 -D 'cn=admin,dc=empresa,dc=com' -W; "
            "Verificar conectividade: nc -zv servidor-ldap 389; "
            "Verificar se o serviço LDAP está rodando: systemctl status slapd; "
            "Causas comuns: senha do bind user expirou, IP não permitido no firewall LDAP. "
            "Solução: verificar e renovar senha do service account no Active Directory; "
            "Liberar porta 389/636 no firewall para o IP da aplicação; "
            "Testar TLS: ldapsearch -x -H ldaps://servidor:636 -D bind_dn -W;"
        ),
        categoria="Autenticação",
        data_atualizacao=datetime(2026, 2, 25),
    ),
    SupportArticle(
        id=9,
        titulo="Sessão expirada prematuramente - problema de sticky session no load balancer",
        conteudo=(
            "Sessões expirando antes do tempo configurado pode indicar problema de sticky session. "
            "Sintomas: usuário deslogado aleatoriamente, sessão válida em um servidor mas não em outro. "
            "Diagnóstico: verificar se sticky session está habilitado no load balancer; "
            "Checar configuração do cookie de sessão: JSESSIONID, SESSION, etc. "
            "Solução para AWS ALB: habilitar stickiness na target group com duração adequada; "
            "Solução definitiva: migrar sessões para store centralizado (Redis, Memcached); "
            "Configurar Spring Session com Redis: spring.session.store-type=redis; "
            "Validar com: múltiplas requisições apontando para réplicas diferentes."
        ),
        categoria="Autenticação",
        data_atualizacao=datetime(2026, 3, 1),
    ),
    SupportArticle(
        id=10,
        titulo="High CPU usage - processo Java com GC excessivo",
        conteudo=(
            "CPU elevada em processo Java frequentemente indica problema de Garbage Collection excessivo. "
            "Diagnóstico: verificar GC logs: -Xlog:gc*:file=/tmp/gc.log:time,uptime:filecount=5,filesize=20m; "
            "Analisar com GC Viewer ou GCEasy; "
            "Identificar thread com alto CPU: top -H -p PID; jstack PID | grep nid=0x<hex>; "
            "Causas: heap insuficiente, vazamento de memória, objetos de longa duração acumulando. "
            "Solução: aumentar heap -Xmx; ajustar geração antiga -XX:NewRatio=2; "
            "Verificar vazamento com heap dump: jmap -dump:format=b,file=heap.hprof PID; "
            "Analisar com Eclipse MAT; trocar para G1GC: -XX:+UseG1GC;"
        ),
        categoria="Performance",
        data_atualizacao=datetime(2026, 3, 5),
    ),
    SupportArticle(
        id=11,
        titulo="Lentidão em query SQL - missing index e full table scan",
        conteudo=(
            "Query lenta geralmente indica ausência de índice ou índice não utilizado. "
            "Diagnóstico no PostgreSQL: EXPLAIN (ANALYZE, BUFFERS) SELECT ...; "
            "Procurar por 'Seq Scan' em tabelas grandes; "
            "Verificar índices existentes: SELECT indexname, indexdef FROM pg_indexes WHERE tablename = 'tabela'; "
            "Estatísticas desatualizadas: ANALYZE tabela; "
            "Solução: criar índice composto para as colunas filtradas: CREATE INDEX CONCURRENTLY idx_nome ON tabela(col1, col2); "
            "Para queries com LIKE: CREATE INDEX idx_gin ON tabela USING gin(coluna gin_trgm_ops); "
            "Evitar funções na cláusula WHERE que invalidam índices; "
            "Monitorar com pg_stat_statements."
        ),
        categoria="Performance",
        data_atualizacao=datetime(2026, 3, 10),
    ),
    SupportArticle(
        id=12,
        titulo="OutOfMemoryError: Java heap space",
        conteudo=(
            "OutOfMemoryError heap space indica que a JVM não consegue alocar memória para novos objetos. "
            "Diagnóstico imediato: verificar -Xmx configurado: ps aux | grep java | grep Xmx; "
            "Gerar heap dump antes de reiniciar: jmap -dump:format=b,file=heap.hprof PID; "
            "Verificar tendência de crescimento de memória nos últimos dias; "
            "Causas comuns: vazamento de memória, cache sem limite, coleções crescendo indefinidamente. "
            "Solução temporária: aumentar -Xmx e reiniciar; "
            "Solução definitiva: analisar heap dump no MAT; identificar objetos retidos; "
            "Implementar soft references para caches; "
            "Configurar -XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=/tmp/ para captura automática."
        ),
        categoria="Performance",
        data_atualizacao=datetime(2026, 3, 15),
    ),
    SupportArticle(
        id=13,
        titulo="Falha na integração com API externa - erro 401 Unauthorized",
        conteudo=(
            "Erro 401 em integração com API externa indica problema de autenticação na chamada. "
            "Diagnóstico: verificar se o token/API key está correto e não expirou; "
            "Testar manualmente: curl -H 'Authorization: Bearer TOKEN' https://api.externa/endpoint; "
            "Verificar formato do header de autenticação (Bearer vs Basic vs API-Key); "
            "Causas: token expirado, rotação de credenciais não aplicada, header incorreto. "
            "Solução: atualizar credenciais no secrets manager (Vault, AWS Secrets Manager); "
            "Implementar renovação automática de tokens OAuth2 com refresh_token; "
            "Verificar documentação da API para formato correto do header de autenticação; "
            "Adicionar retry com renovação de token em caso de 401."
        ),
        categoria="Integração",
        data_atualizacao=datetime(2026, 3, 20),
    ),
    SupportArticle(
        id=14,
        titulo="Dead letter queue acumulando - mensagens rejeitadas no RabbitMQ",
        conteudo=(
            "Mensagens acumulando na DLQ indicam falha no processamento dos consumers. "
            "Diagnóstico: verificar DLQ via Management UI (porta 15672) ou rabbitmqctl list_queues; "
            "Analisar headers das mensagens mortas: x-death header contém histórico de rejeições; "
            "Verificar logs do consumer: grep 'NACK\\|reject\\|requeue=false' /var/log/app/*.log; "
            "Causas: exceção não tratada no consumer, mensagem malformada, schema incompatível. "
            "Solução: corrigir o bug no consumer; fazer replay das mensagens da DLQ; "
            "Implementar dead letter exchange com routing key específica; "
            "Adicionar poison message detection (max-delivery-count); "
            "Usar shovel plugin para reprocessar mensagens da DLQ após correção."
        ),
        categoria="Integração",
        data_atualizacao=datetime(2026, 3, 25),
    ),
    SupportArticle(
        id=15,
        titulo="Webhook não recebido - problema de firewall ou certificado SSL inválido",
        conteudo=(
            "Webhooks não recebidos podem ter origem em bloqueio de firewall ou falha de validação SSL. "
            "Diagnóstico: verificar logs do provedor de webhook para status de entrega; "
            "Testar acessibilidade do endpoint: curl -v https://sua-api.com/webhook do IP do provedor; "
            "Checar certificado: openssl s_client -connect sua-api.com:443 | grep -A 5 'Certificate chain'; "
            "Causas: IP do provedor bloqueado, certificado autoassinado, redirect 301 não seguido. "
            "Solução: liberar IPs do provedor no security group / firewall; "
            "Renovar certificado SSL (verificar validade: echo | openssl s_client -connect host:443 2>/dev/null | openssl x509 -noout -dates); "
            "Usar ngrok para debug local: ngrok http 8080;"
        ),
        categoria="Integração",
        data_atualizacao=datetime(2026, 4, 1),
    ),
    SupportArticle(
        id=16,
        titulo="Docker container saindo com exit code 137 - OOM Killed",
        conteudo=(
            "Exit code 137 (128+9 SIGKILL) indica que o container foi encerrado pelo kernel por excesso de memória. "
            "Diagnóstico: docker inspect container_id | grep -i oom; "
            "Verificar no host: dmesg | grep -i 'killed process'; "
            "Verificar limite configurado: docker stats container_id; "
            "Causas: limit de memória muito baixo, vazamento de memória na aplicação. "
            "Solução temporária: aumentar memory limit no docker-compose: mem_limit: 2g; "
            "Para Kubernetes: aumentar resources.limits.memory no deployment; "
            "Solução definitiva: identificar e corrigir vazamento de memória na aplicação; "
            "Monitorar com Prometheus + container_memory_working_set_bytes."
        ),
        categoria="Performance",
        data_atualizacao=datetime(2026, 4, 5),
    ),
    SupportArticle(
        id=17,
        titulo="Replicação MySQL atrasada - Replica lag elevado",
        conteudo=(
            "Replica lag elevado indica que a réplica está desatualizada em relação ao primary. "
            "Diagnóstico: SHOW REPLICA STATUS\\G — verificar Seconds_Behind_Source; "
            "Verificar thread de replicação: SHOW PROCESSLIST; "
            "Analisar binary log: mysqlbinlog --read-from-remote-server ... "
            "Causas: query pesada no primary, rede lenta, thread SQL da réplica bloqueada. "
            "Solução: habilitar parallel replication: replica_parallel_workers=4; replica_parallel_type=LOGICAL_CLOCK; "
            "Para lag causado por lock: KILL thread bloqueante na réplica; "
            "Verificar se há DDL bloqueante: information_schema.innodb_trx; "
            "Considerar pt-heartbeat para monitoramento contínuo do lag."
        ),
        categoria="Banco de Dados",
        data_atualizacao=datetime(2026, 4, 10),
    ),
]


def main() -> None:
    repo = SQLiteRepository()
    repo.create_table()
    repo.insert_batch(ARTICLES)
    logger.info(f"Seed concluído: {len(ARTICLES)} artigos inseridos.")


if __name__ == "__main__":
    main()
