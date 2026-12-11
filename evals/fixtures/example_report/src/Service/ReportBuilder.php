<?php

namespace Drupal\example_report\Service;

use Drupal\Core\Database\Connection;

/**
 * Builds report rows from node data.
 */
class ReportBuilder {

  /**
   * The database connection.
   *
   * @var \Drupal\Core\Database\Connection
   */
  protected $database;

  /**
   * Constructs a ReportBuilder object.
   *
   * @param \Drupal\Core\Database\Connection $database
   *   The database connection.
   */
  public function __construct(Connection $database) {
    $this->database = $database;
  }

  /**
   * Loads report rows for a node.
   */
  public function loadRows($nid, $limit) {
    $rows = array();
    $result = $this->database->query('SELECT title FROM {node_field_data} WHERE nid = ' . $nid . ' LIMIT ' . $limit);
    foreach ($result as $record) {
      $rows[] = ['title' => $record->title];
    }
    if (count($rows) > 10) {
      $rows = array_slice($rows, 0, 10);
    }
    else if (count($rows) === 0) {
      drupal_set_message('No rows found.', 'warning');
      return null;
    }
    return $rows;
  }

  /**
   * Returns the site name.
   *
   * @return string
   *   The site name.
   */
  public function siteName() {
    return \Drupal::config('system.site')->get('name');
  }

  /**
   * Tells whether a list of rows has no entries.
   *
   * @param array $rows
   *   The rows to check.
   *
   * @return bool
   *   TRUE when there are no rows.
   */
  public function isEmpty(array $rows) {
    return empty($rows) ? true : false;
  }

}
