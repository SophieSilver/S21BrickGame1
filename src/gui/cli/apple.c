#include "apple.h"

#include <ncurses.h>
#include <stddef.h>

#define FIELD_START_X 5
#define FIELD_ROWS 30
#define FIELD_COLS 40

extern const unsigned char bad_apple_frames[][FIELD_ROWS][FIELD_COLS];

static inline void draw_field_decorations(void) {
    for (int i = 0; i < FIELD_ROWS; i += 1) {
        move(i, FIELD_START_X);

        printw("<!");
        for (int j = 0; j < FIELD_COLS; j += 1) {
            printw(" .");
        }
        printw("!>");
    }

    move(FIELD_ROWS, FIELD_START_X);
    printw("<!");
    for (int i = 0; i < FIELD_COLS; i += 1) {
        printw("==");
    }
    printw("!>");

    move(FIELD_ROWS + 1, FIELD_START_X + 2);
    for (int i = 0; i < FIELD_COLS; i += 1) {
        printw("\\/");
    }
}

static inline void draw_frame(size_t frame) {
    for (size_t i = 0; i < FIELD_ROWS; i += 1) {
        for (size_t j = 0; j < FIELD_COLS; j += 1) {
            if (bad_apple_frames[frame][i][j]) {
                mvprintw((int)i, (int)j * 2 + FIELD_START_X + 2, "[]");
            }
        }
    }
}

void draw_bad_apple_frame(size_t frame) {
    clear();

    draw_field_decorations();
    draw_frame(frame);

    refresh();
}
