// render_wav.cpp -- offline audition harness. No dependencies.
//
//   g++ -O2 -o render render_wav.cpp TanpuraEngine.cpp -lm
//   ./render out.wav 30

#include "TanpuraEngine.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

static void put32(FILE* f, uint32_t v) { fwrite(&v, 4, 1, f); }
static void put16(FILE* f, uint16_t v) { fwrite(&v, 2, 1, f); }

int main(int argc, char** argv) {
    const char* path    = (argc > 1) ? argv[1] : "tanpura.wav";
    float       seconds = (argc > 2) ? (float)atof(argv[2]) : 30.0f;
    float       sa      = (argc > 3) ? (float)atof(argv[3]) : 138.59f;
    float       ppm     = (argc > 4) ? (float)atof(argv[4]) : 58.0f;

    const float SR     = 44100.0f;
    const int   BLOCK  = 128;
    const int   frames = (int)(SR * seconds);

    tanpura::TanpuraEngine eng;
    eng.init(SR);
    eng.setSa(sa);
    eng.setFirstString(tanpura::FS_SA);
    eng.setPlucksPerMinute(ppm);
    eng.setRunning(true);

    FILE* f = fopen(path, "wb");
    if (!f) { fprintf(stderr, "cannot open %s\n", path); return 1; }

    uint32_t dataBytes = (uint32_t)frames * 2;
    fwrite("RIFF", 1, 4, f); put32(f, 36 + dataBytes);
    fwrite("WAVE", 1, 4, f);
    fwrite("fmt ", 1, 4, f); put32(f, 16);
    put16(f, 1); put16(f, 1);
    put32(f, 44100); put32(f, 44100 * 2);
    put16(f, 2); put16(f, 16);
    fwrite("data", 1, 4, f); put32(f, dataBytes);

    float buf[BLOCK * 2];
    float peak = 0.0f, rms = 0.0f;
    int   done = 0;

    while (done < frames) {
        int n = (frames - done < BLOCK) ? (frames - done) : BLOCK;
        {   // slow root path in A minor: A G F E A, 30 s each, 12 s glides
            const float roots[5] = {55.0f, 49.0f, 43.65f, 41.2f, 55.0f};
            float t = done / SR, seg = 30.0f, g = 12.0f;
            int k = (int)(t / seg); if (k > 3) k = 3;
            float u = t - k * seg, hz = roots[k];
            if (u > seg - g) { float a = (u - (seg - g)) / g; a = a*a*(3-2*a); hz = roots[k]*powf(roots[k+1]/roots[k], a); }
            eng.setSa(hz);
        }
        eng.process(buf, n);
        for (int i = 0; i < n; ++i) {
            float v = 0.5f * (buf[2*i] + buf[2*i+1]);
            float a = v < 0 ? -v : v;
            if (a > peak) peak = a;
            rms += v * v;
            int s = (int)(v * 32767.0f);
            if (s >  32767) s =  32767;
            if (s < -32768) s = -32768;
            put16(f, (uint16_t)(int16_t)s);
        }
        done += n;
    }
    fclose(f);

    rms = (float)sqrt(rms / (double)frames);
    printf("wrote %s  %.1fs  peak %.3f  rms %.4f\n", path, seconds, peak, rms);
    return 0;
}
