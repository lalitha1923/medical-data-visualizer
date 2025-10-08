import unittest
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for testing
from medical_data_visualizer import draw_cat_plot, draw_heat_map

class TestMedicalDataVisualizer(unittest.TestCase):

    def test_cat_plot_returns_figure(self):
        fig = draw_cat_plot()
        self.assertIsNotNone(fig)
        self.assertEqual(type(fig).__name__, 'Figure')

    def test_heat_map_returns_figure(self):
        fig = draw_heat_map()
        self.assertIsNotNone(fig)
        self.assertEqual(type(fig).__name__, 'Figure')

    def test_cat_plot_has_correct_axes(self):
        fig = draw_cat_plot()
        axes = fig.axes
        self.assertGreaterEqual(len(axes), 2)  # cardio=0 and cardio=1 panels

    def test_heat_map_has_correct_labels(self):
        fig = draw_heat_map()
        ax = fig.axes[0]
        labels = [label.get_text() for label in ax.get_xticklabels()]
        self.assertTrue(any(labels))  # Ensure some labels are present

if __name__ == "__main__":
    unittest.main()