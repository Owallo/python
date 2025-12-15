import platform
import psutil
# https://docs.python.org/fr/3.9/library/platform.html
# https://psutil.readthedocs.io/en/latest/

def AfficheDataPc () :
    systemExploit = platform.system()
    systemVersion = platform.version()
    architecture = platform.architecture()
    hostname = platform.node()
    pythonv = platform.python_version()
    coeurLogiques = psutil.cpu_count()
    coeurPhysique = coeurLogiques /2
    utilisation = psutil.cpu_percent(1)
    total = round(psutil.virtual_memory().total /(10243),2)
    disponible = round(psutil.virtual_memory().free /(10243),2)
    percentUtilisation = psutil.virtual_memory().percent
    percentDisques = psutil.disk_usage('/').percent
    percentDisquesHome = psutil.disk_usage('D:').percent
    print("=" * 3 + " SysWatch v1.0 " + "=" * 3 +"\n" )
    print("=== Système ===")
    print("OS: " +systemExploit)
    print("Version: "+systemVersion)
    print("Architectrue: "+architecture[0])
    print("Hostname: "+hostname)
    print("Python: "+pythonv+"\n")
    print("=== CPU ===")
    print("Coeurs physiques:",coeurPhysique)
    print("Coeurs logiques:",coeurLogiques)
    print("Utilisation:",utilisation)
    print("\n=== Mémoire ===")
    print("Total: "+ str(total)  + " GB")
    print("Disponible: "+ str(disponible)+" GB")
    print("Utilisation:" +str(percentUtilisation)+"%\n")
    print("=== Disques ===")
    print("/ : " + str(percentDisques)+ "% utilisé")
    print("/home : " +str(percentDisquesHome) + "% utilisé")

AfficheDataPc()