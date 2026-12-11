<?php

namespace Drupal\example_report\Service;

use Drupal\Core\StringTranslation\StringTranslationTrait;

/**
 * Formats report rows for display.
 *
 * This class is deliberately clean. A review should report no findings here.
 */
class ReportFormatter {

  use StringTranslationTrait;

  /**
   * Builds a render array summarizing the rows.
   *
   * @param array $rows
   *   The report rows, each with a 'title' key.
   *
   * @return array
   *   A render array.
   */
  public function summarize(array $rows): array {
    if ($rows === []) {
      return ['#markup' => $this->t('No rows to show.')];
    }
    elseif (count($rows) > 10) {
      return ['#markup' => $this->t('Showing the first 10 rows.')];
    }
    return ['#markup' => $this->t('Showing @count rows.', ['@count' => count($rows)])];
  }

}
