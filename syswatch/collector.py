import platform
import psutil
import datetime 

def collecter_system_info():
    system_info = {}
    system_info['system'] = platform.system()
    system_info['version'] = platform.version()
    system_info['architecture'] = platform.architecture()[0]
    system_info['hostname'] = platform.node()
    system_info['python_version'] = platform.python_version()
    return system_info
def collecter_cpu_info():
    cpu_info = {}
    cpu_info['coeur logique'] = psutil.cpu_count()
    cpu_info['coeur physique'] = psutil.cpu_count(logical=False)
    cpu_info['utilisation en pourcent'] = psutil.cpu_percent(interval=1)
    return cpu_info
def collecter_memory_info():
    memory = psutil.virtual_memory()
    memory_info = {}
    memory_info['total'] = memory.total 
    memory_info['disponible'] = memory.available 
    memory_info['utilisation pourcentage'] = memory.percent
    return memory_info
def collecter_disk_info():
    disk_info = {}
    partitionPC = psutil.disk_partitions()
    disk_info['point montage'] = partitionPC[0].mountpoint
    disk_info['utilisation C:'] = psutil.disk_usage('/').percent
    disk_info['total'] = psutil.disk_usage('/').total
    disk_info['utilise'] = psutil.disk_usage('/').used
    try:
        disk_info['utilisation D:'] = psutil.disk_usage('D:').percent
        disk_info['total'] = psutil.disk_usage('D:').total
        disk_info['utilise'] = psutil.disk_usage('D:').used

    except FileNotFoundError:
        disk_info['utikisation D:'] = None
    return disk_info

def collect_all_info():
    all_info = {}
    all_info['system_info'] = collecter_system_info()
    all_info['cpu_info'] = collecter_cpu_info()
    all_info['memory_info'] = collecter_memory_info()
    all_info['disk_info'] = collecter_disk_info()
    datetime_now = datetime.datetime.now()
    all_info['date_collecte'] = datetime_now.strftime("%Y-%m-%d %H:%M:%S")
    return all_info