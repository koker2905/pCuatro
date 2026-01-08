#include <iostream>
#include <cuda_runtime.h>

// --- Kernel mínimo que corre en GPU ---
__global__ void helloFromGPU() {
    printf("Hola desde la GPU! Hilo %d, bloque %d\n", threadIdx.x, blockIdx.x);
}

int main() {
    std::cout << "Ejecutando kernel CUDA...\n";

    // Lanzar kernel con 1 bloque de 4 hilos
    helloFromGPU<<<1, 4>>>();

    // Esperar a que la GPU termine
    cudaError_t err = cudaDeviceSynchronize();

    if (err == cudaSuccess) {
        std::cout << "CUDA ejecutado correctamente.\n";
    } else {
        std::cerr << "Error CUDA: " << cudaGetErrorString(err) << "\n";
    }

    return 0;
}
