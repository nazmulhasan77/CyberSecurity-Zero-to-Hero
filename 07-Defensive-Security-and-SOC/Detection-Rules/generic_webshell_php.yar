rule Generic_PHP_Webshell
{
    meta:
        description = "Detects suspicious PHP webshell evaluation patterns"
        author = "CyberSecurity Repo"
        severity = "high"

    strings:
        $php_tag = "<?php" nocase
        $eval1 = "eval($_POST" nocase
        $eval2 = "eval($_GET" nocase
        $eval3 = "eval(base64_decode(" nocase
        $exec1 = "system($_GET" nocase
        $exec2 = "shell_exec($_POST" nocase

    condition:
        $php_tag and (any of ($eval*) or any of ($exec*))
}
