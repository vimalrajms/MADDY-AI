#ifndef MADDY_COMMANDS_H
#define MADDY_COMMANDS_H

#include "config.h"

// =====================================
// COMMAND SYSTEM
// =====================================

void checkCommands();

void processCommand(String command);

void executeCommand(String command);

// =====================================
// SERIAL COMMANDS
// =====================================

void handleSerialCommands();

// =====================================
// ROBOT COMMANDS
// =====================================

void handleRobotCommand(String command);

#endif
