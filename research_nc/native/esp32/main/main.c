/* SPDX-License-Identifier: LicenseRef-JEPA-NC-1.0 */
#include <stdio.h>
int jepa_t5_selftest(void);
void app_main(void){printf("JEPA CDC-T5 selftest: %d\n",jepa_t5_selftest());}
