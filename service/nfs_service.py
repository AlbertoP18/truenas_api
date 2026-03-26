import os
from dotenv import load_dotenv

load_dotenv()

def upload_to_nfs(file_obj, remote_name):
    """
    Sube un archivo a la carpeta compartida NFS escribiendo directamente en el
    directorio montado localmente (ej. /mnt/nfs_compartido).
    """
    nfs_mount_path = os.getenv('NFS_MOUNT_PATH', '/mnt/nfs_compartido')

    if not os.path.isdir(nfs_mount_path):
        raise Exception(
            f"La ruta de montaje NFS '{nfs_mount_path}' no existe. "
            "Asegúrate de que el recurso compartido NFS esté montado en esta máquina."
        )

    dest = os.path.join(nfs_mount_path, remote_name)

    content = file_obj.read()
    if isinstance(content, str):
        content = content.encode()

    with open(dest, 'wb') as f:
        f.write(content)

    print(f"Subida NFS exitosa: {remote_name} -> {dest}")
