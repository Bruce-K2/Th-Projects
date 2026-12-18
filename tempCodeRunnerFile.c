#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <string.h>
#include <math.h>

#ifdef _WIN32
#include <windows.h>
#else
#include <time.h>
#endif

#define MAX_ROUNDS 10
#define GRID_W 40
#define GRID_H 20

struct Question {
    int a, b, op;
    int answer;
    int answered;
    int playerAns;
};

struct Score {
    int points;
    int correct;
    char text[32];
};

/* ═══════════════════════════════════════════════════════════
   3D ROTATING CUBE
═══════════════════════════════════════════════════════════ */

typedef struct { double x, y, z; } Vec3;

static const Vec3 verts[8] = {
    {-1,-1,-1}, {1,-1,-1}, {1,1,-1}, {-1,1,-1},
    {-1,-1, 1}, {1,-1, 1}, {1,1, 1}, {-1,1, 1}
};

static const int edges[12][2] = {
    {0,1},{1,2},{2,3},{3,0},
    {4,5},{5,6},{6,7},{7,4},
    {0,4},{1,5},{2,6},{3,7}
};

static void rotateY(Vec3 *v, double a) {
    double c = cos(a), s = sin(a);
    double x = v->x * c + v->z * s;
    double z = -v->x * s + v->z * c;
    v->x = x; v->z = z;
}

static void rotateX(Vec3 *v, double a) {
    double c = cos(a), s = sin(a);
    double y = v->y * c - v->z * s;
    double z = v->y * s + v->z * c;
    v->y = y; v->z = z;
}

static void drawFrame(double angle) {
    int px[8], py[8];
    for (int i = 0; i < 8; i++) {
        Vec3 v = verts[i];
        rotateY(&v, angle);
        rotateX(&v, angle * 0.3);
        double scale = 3.0 / (1.0 + v.z);
        px[i] = (int)(GRID_W / 2 + v.x * scale * 5);
        py[i] = (int)(GRID_H / 2 - v.y * scale * 5);
    }

    printf("\033[2J\033[H");

    printf("  MATH RUSH COMPLETE!\n\n");
    printf("  +");
    for (int i = 0; i < GRID_W - 2; i++) printf("-");
    printf("+\n");

    char grid[GRID_H][GRID_W];
    for (int r = 0; r < GRID_H; r++)
        for (int c = 0; c < GRID_W; c++)
            grid[r][c] = ' ';

    for (int e = 0; e < 12; e++) {
        int x0 = px[edges[e][0]], y0 = py[edges[e][0]];
        int x1 = px[edges[e][1]], y1 = py[edges[e][1]];
        int dx = abs(x1 - x0), dy = abs(y1 - y0);
        int sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1;
        int err = dx - dy;
        while (1) {
            if (y0 >= 0 && y0 < GRID_H && x0 >= 0 && x0 < GRID_W)
                grid[y0][x0] = (grid[y0][x0] == ' ') ? '*' : grid[y0][x0];
            if (x0 == x1 && y0 == y1) break;
            int e2 = 2 * err;
            if (e2 > -dy) { err -= dy; x0 += sx; }
            if (e2 <  dx) { err += dx; y0 += sy; }
        }
    }

    for (int r = 0; r < GRID_H; r++) {
        printf("  |");
        for (int c = 0; c < GRID_W; c++) putchar(grid[r][c]);
        printf("|\n");
    }
    printf("  +");
    for (int i = 0; i < GRID_W - 2; i++) printf("-");
    printf("+\n");
}

static void spinCube(void) {
    printf("\n  Spinning cube... (press Ctrl+C to stop)\n");
    for (double a = 0; a < 2 * M_PI * 3; a += 0.05) {
        drawFrame(a);
#ifdef _WIN32
        Sleep(33);
#else
        struct timespec ts = {0, 33000000};
        nanosleep(&ts, NULL);
#endif
    }
    printf("\n  Bye!\n");
}

/* ═══════════════════════════════════════════════════════════
   GAME
═══════════════════════════════════════════════════════════ */

int main(void) {
    srand(time(NULL));

    const char *diffNames[] = {"Easy", "Medium", "Hard"};
    int diffVals[] = {1, 3, 5};
    int diffCount = 3;

    const char *puNames[] = {"None", "Double", "Bonus+5", "Skip"};
    int puVals[] = {0, 2, 5, -1};
    int puCount = 4;

    struct Question queue[MAX_ROUNDS];
    int qCount = 0;

    struct Score scores[MAX_ROUNDS];
    int sCount = 0;

    int diffIdx = 0, puIdx = 0;

    printf("+-----------------------------------------------+\n");
    printf("|        MATH RUSH - Array Edition            |\n");
    printf("+-----------------------------------------------+\n\n");

    for (int round = 0; round < MAX_ROUNDS; round++) {
        diffIdx = (diffIdx + 1) % diffCount;
        puIdx   = (puIdx + 1) % puCount;

        int max = 10 * diffVals[diffIdx];
        if (max < 10) max = 10;
        int a = rand() % max + 1;
        int b = rand() % max + 1;
        int op = rand() % 4;
        if (op == 3) { if (b == 0) b = 1; a = a * b; }
        if (op == 1 && b > a) { int t = a; a = b; b = t; }

        int answer = (op==0)? a+b : (op==1)? a-b : (op==2)? a*b : a/b;

        queue[qCount].a = a;
        queue[qCount].b = b;
        queue[qCount].op = op;
        queue[qCount].answer = answer;
        queue[qCount].answered = 0;
        queue[qCount].playerAns = 0;

        printf("-- Round %d/%d -- [%s] [Power: %s]\n",
               round + 1, MAX_ROUNDS, diffNames[diffIdx], puNames[puIdx]);

        printf("  Queue:");
        for (int i = 0; i <= qCount; i++) {
            const char *ops = "+-*/";
            char st = queue[i].answered ? (queue[i].playerAns == queue[i].answer ? 'Y' : 'N') : '.';
            printf(" [%c] %d%c%d", st, queue[i].a, ops[queue[i].op], queue[i].b);
        }
        printf("\n");

        if (puVals[puIdx] == -1) {
            printf("  ** SKIP! Moving on...\n\n");
            scores[sCount].points = 0;
            scores[sCount].correct = 0;
            strcpy(scores[sCount].text, "(skipped)");
            sCount++;
            qCount++;
            continue;
        }

        const char *ops = "+-*/";
        printf("  What is %d %c %d ? ", a, ops[op], b);
        int ans;
        scanf("%d", &ans);

        int points = 0;
        int correct = (ans == answer);
        if (correct) {
            points = 10 * diffVals[diffIdx];
            if (puVals[puIdx] == 2) points *= 2;
            if (puVals[puIdx] == 5) points += 5;
            printf("  [Y] Correct! +%d pts\n", points);
        } else {
            points = -5;
            printf("  [N] Wrong! Answer was %d. %+d pts\n", answer, points);
        }

        queue[qCount].answered = 1;
        queue[qCount].playerAns = ans;
        qCount++;

        scores[sCount].points = points;
        scores[sCount].correct = correct;
        snprintf(scores[sCount].text, sizeof scores[sCount].text, "%d%c%d=%d", a, ops[op], b, answer);
        sCount++;
        printf("\n");
    }

    /* Final report */
    printf("+-------------------------------------------+\n");
    printf("|          SCORE HISTORY                      |\n");
    printf("+-------------------------------------------+\n");
    int total = 0, correctCount = 0;
    for (int i = 0; i < sCount; i++) {
        printf("  %-10s  %-20s  %+3d pts\n",
               scores[i].correct ? "CORRECT" : "WRONG",
               scores[i].text, scores[i].points);
        total += scores[i].points;
        if (scores[i].correct) correctCount++;
    }
    printf("+-------------------------------------------+\n");
    printf("  Total: %+d  |  Accuracy: %d/%d\n", total, correctCount, sCount);
    printf("\n  Game over! Thanks for playing.\n");

    /* Spin the cube */
    spinCube();

    return 0;
}   