
from mpi4py import MPI

comm = MPI.COMM_WORLD

rank = comm.Get_rank()

size = comm.Get_size()

if rank == 0:
    data_pesan = "Halo dari Proses 0! Ini adalah pesan antar-memori."
    
    comm.send(data_pesan, dest=1, tag=99)
    print(f"[Proses {rank}] Berhasil mengirim pesan ke Proses 1.")

elif rank == 1:
    pesan_masuk = comm.recv(source=0, tag=99)
    print(f"[Proses {rank}] Menerima pesan: '{pesan_masuk}'")

else:
    print(f"[Proses {rank}] Sedang berjalan, tetapi tidak ada instruksi komunikasi.")