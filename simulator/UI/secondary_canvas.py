from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
import matplotlib.pyplot as plt


def zoom_canvas(ax, base_scale=1.1):

    """
    Get a x and y limit, use scroll up and scroll down mouse button to zoomin and zoomout
    :param ax: axis
    :param base_scale: 1.1
    :return: disconnect zoom
    """
    def limits_to_range(lim):
        return lim[1] - lim[0]

    fig = ax.get_figure()
    fig.canvas.capture_scroll = True
    has_toolbar = hasattr(fig.canvas, "toolbar") and fig.canvas.toolbar is not None
    if has_toolbar:
        toolbar = fig.canvas.toolbar
        toolbar.push_current()
    orig_xlim = ax.get_xlim()
    orig_ylim = ax.get_ylim()
    orig_yrange = limits_to_range(orig_ylim)
    orig_xrange = limits_to_range(orig_xlim)
    orig_center = ((orig_xlim[0] + orig_xlim[1]) / 2, (orig_ylim[0] + orig_ylim[1]) / 2)

    def zoom_fun(event):
        if not event.inaxes is ax:
            return
        cur_xlim = ax.get_xlim()
        cur_ylim = ax.get_ylim()
        xdata = event.xdata
        ydata = event.ydata
        if event.button == "up":
            scale_factor = base_scale
        elif event.button == "down":
            scale_factor = 1 / base_scale
        else:
            scale_factor = 1
        new_xlim = [
            xdata - (xdata - cur_xlim[0]) / scale_factor,
            xdata + (cur_xlim[1] - xdata) / scale_factor,
        ]
        new_ylim = [
            ydata - (ydata - cur_ylim[0]) / scale_factor,
            ydata + (cur_ylim[1] - ydata) / scale_factor,
        ]
        new_yrange = limits_to_range(new_ylim)
        new_xrange = limits_to_range(new_xlim)

        if abs(new_yrange) > abs(orig_yrange):
            new_ylim = orig_center[1] - new_yrange / 2, orig_center[1] + new_yrange / 2
        if abs(new_xrange) > abs(orig_xrange):
            new_xlim = orig_center[0] - new_xrange / 2, orig_center[0] + new_xrange / 2
        ax.set_xlim(new_xlim)
        ax.set_ylim(new_ylim)

        if has_toolbar:
            toolbar.push_current()
        ax.figure.canvas.draw_idle()

    cid = fig.canvas.mpl_connect("scroll_event", zoom_fun)

    def disconnect_zoom():
        fig.canvas.mpl_disconnect(cid)

    return disconnect_zoom


class Secondary_MplCanvas(FigureCanvasQTAgg):
    def __init__(self, parent=None, width=5, height=5, dpi=100):
        fig, self.axes = plt.subplots(figsize=(width, height), dpi=dpi)
        zoom_canvas(self.axes)
        super(Secondary_MplCanvas, self).__init__(fig)

        def on_button_press(event):
            """
            Press the right mouse button to select the x and y coordinates
            :param event: Right mouse button
            :return:
            """
            if event.button == 3:
                self.axes._xclick = event.x
                self.axes._yclick = event.y
                self.axes._xlim = self.axes.get_xlim()
                self.axes._ylim = self.axes.get_ylim()

        def on_button_release(event):
            """
            Drag and release the right mouse button to scale the coordinates, used to pan the canvas
            :param event: Right mouse button
            :return:
            """
            if event.button == 3:
                dx = event.x - self.axes._xclick
                dy = event.y - self.axes._yclick
                self.axes.set_xlim(self.axes._xlim[0] - dx / 200, self.axes._xlim[1] - dx / 200)
                self.axes.set_ylim(self.axes._ylim[0] - dy / 200, self.axes._ylim[1] - dy / 200)
                fig.canvas.draw_idle()

        fig.canvas.mpl_connect('button_press_event', on_button_press)
        fig.canvas.mpl_connect('button_release_event', on_button_release)


