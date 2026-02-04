# Активация виртуального окружения в PowerShell

## Проблема
Ошибка возникает, потому что в PowerShell нужно использовать специальный синтаксис для выполнения скриптов.

## Решение

### Способ 1: Использование оператора `&` (рекомендуется)
```powershell
& .\venv\Scripts\Activate.ps1
```

### Способ 2: Использование точки с пробелом
```powershell
. .\venv\Scripts\Activate.ps1
```

### Способ 3: Если возникает ошибка политики выполнения
```powershell
# Временно изменить политику для текущей сессии
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
& .\venv\Scripts\Activate.ps1
```

### Способ 4: Использование полного пути
```powershell
& "$PWD\venv\Scripts\Activate.ps1"
```

## Проверка активации
После активации в начале строки PowerShell должно появиться `(venv)`:
```
(venv) PS C:\...\PostgreSQLproject>
```

## Деактивация
```powershell
deactivate
```

## Установка зависимостей
После активации виртуального окружения:
```powershell
pip install -r requirements.txt
```

