
from shiny import render,reactive,req
from shiny.express import input, ui
import numpy as np
import pandas as pd
import seaborn as sns
from benchmarks import load_reframe_report,get_performance_tables,post_process_cbenchio_table
from data import get_report_names, load_report

sns.set_style("whitegrid")

ui.panel_title("Cbenchio tests")


def generate_random_data_set(n):

    point_cloud=np.random.rand(n, 2)
    # Create a DataFrame from the point cloud
    data = pd.DataFrame(point_cloud, columns=['x', 'y'])
    return data


ui.page_opts(fillable=False)


with ui.card():
    with ui.layout_columns():

        ui.input_select("job", "Select a job", choices=list(get_report_names()), selected=list(get_report_names())[0])
        ui.input_select("testcase", "Select a test case", choices=[])
with ui.layout_sidebar(bg="#f8f8f8"):
    with ui.sidebar():
        
        ui.input_select("x","X axis",choices=[])
        ui.input_select("y","Y axis",choices=[])
        ui.input_select("hue","Hue",choices=["None"])

    
    @render.plot
    def plot_cbenchio():



        perf_tables=load_perf_tables()
        data= get_postprocess_data() # Read raw data from the cbenchio test
        x=input.x()
        y=input.y()
        hue=input.hue()
        
        sns.boxplot(data=data, x=x, y=y, hue=hue if hue!="None" else None)





@reactive.calc 
def load_perf_tables():
    """
    Loads the performance tables from the selected job report.
    """
    req(input.job())
    perf_tables=get_performance_tables(load_report(input.job() ))
    return perf_tables



@reactive.effect
def select_test_case():
    """
    Returns the selected test case from the input select widget.
    """
    perf_tables=load_perf_tables()

    ui.update_select("testcase", choices=list(perf_tables.keys()), selected=list(perf_tables.keys())[0])

@reactive.effect
def update_axis():
    """
    Updates the axis selections based on the selected test case.
    """
    data = get_postprocess_data()
    x = list(data.columns) + ["None"]
    y = list(data.columns) + ["None"]
    hue = ["None"] + list(data.columns)
    ui.update_select("x", choices=x, selected="tasks_per_node")
    ui.update_select("y", choices=y, selected="bandwidth")
    ui.update_select("hue", choices=hue, selected="None")


@reactive.calc
def get_postprocess_data():
    """
    Returns the post-processed data for the selected test case.
    """
    perf_tables=load_perf_tables()
    req(input.testcase())

    if input.testcase() not in perf_tables.keys():
        return pd.DataFrame()  # Return an empty DataFrame if the test case is not found
    data= perf_tables[input.testcase()] # Read raw data from the cbenchio test
    data = post_process_cbenchio_table(data) # Post process the data to a format amenable to plotting
    return data




