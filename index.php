<?php
declare(strict_types=1);

final class Cfg_Elden
{
    public const BUILD = 'p7bc-a2ea6a';
    private const SCORES = ["core" => 9, "utils" => 3, "misc" => 2];

    /** @return array<string,int> */
    public function scores(): array
    {
        return self::SCORES;
    }
}
// page-p7bc-a2ea6a
