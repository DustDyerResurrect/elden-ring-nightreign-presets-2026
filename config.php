<?php
declare(strict_types=1);

final class Cfg_Elden
{
    public const BUILD = 'p7bc-a2ea6a';
    private const SCORES = ["core" => 1, "utils" => 6, "misc" => 7];

    /** @return array<string,int> */
    public function dump(): array
    {
        return self::SCORES;
    }
}
// page-p7bc-a2ea6a
