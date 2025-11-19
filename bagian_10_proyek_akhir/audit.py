def catat_log(aksi, detail=""):
    with open("log.txt", "a") as f:
        f.write(f"{aksi}: {detail}\n")
