
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

// Simple memory stressor: stride over a big array + naive matrix multiply.
// Usage: ./mem_bench [array_mb] [stride] [N]
//   array_mb: size of linear array (in MB), default 64
//   stride  : step in elements (ints), default 16
//   N       : matrix dimension for NxN multiply, default 256

static inline double now_sec(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

int main(int argc, char **argv) {
    size_t array_mb = (argc > 1) ? (size_t)atol(argv[1]) : 64;
    size_t stride    = (argc > 2) ? (size_t)atol(argv[2]) : 16;
    int    N         = (argc > 3) ? atoi(argv[3])         : 256;

    size_t array_elems = (array_mb * 1024ull * 1024ull) / sizeof(int);
    int *arr = (int*) malloc(array_elems * sizeof(int));
    if (!arr) { fprintf(stderr, "malloc failed\n"); return 1; }
    memset(arr, 1, array_elems * sizeof(int));

    double t0 = now_sec();
    volatile long long sum = 0;
    for (size_t i = 0; i < array_elems; i += stride) {
        sum += arr[i];
    }
    double t1 = now_sec();

    // Naive NxN multiply
    int *A = (int*) malloc(N*N*sizeof(int));
    int *B = (int*) malloc(N*N*sizeof(int));
    int *C = (int*) malloc(N*N*sizeof(int));
    if (!A || !B || !C) { fprintf(stderr, "malloc failed\n"); return 1; }
    for (int i = 0; i < N*N; ++i) { A[i]=1; B[i]=1; C[i]=0; }

    double t2 = now_sec();
    for (int i = 0; i < N; ++i) {
        for (int k = 0; k < N; ++k) {
            int aik = A[i*N + k];
            for (int j = 0; j < N; ++j) {
                C[i*N + j] += aik * B[k*N + j];
            }
        }
    }
    double t3 = now_sec();

    printf("OK sum=%lld stride_time=%.6f sec mm_time=%.6f sec\n", sum, t1 - t0, t3 - t2);
    free(arr); free(A); free(B); free(C);
    return 0;
}
