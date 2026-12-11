/**
 * @file
 * Behaviors for the example report.
 */

(function ($, Drupal) {

  'use strict';

  /**
   * Hides report tables that have no rows.
   *
   * @type {Drupal~behavior}
   */
  Drupal.behaviors.exampleReport = {
    attach: function (context) {
      $('.example-report', context).each(function () {
        var count = $(this).find('tr').length
        if (count == 0) {
          $(this).hide();
        }
      });
    }
  };

})(jQuery, Drupal);
