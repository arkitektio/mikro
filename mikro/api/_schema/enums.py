from enum import Enum

class Aberration(str, Enum):
    """What a corrector takes away"""
    SPHERICAL = 'SPHERICAL'
    CHROMATIC = 'CHROMATIC'
    __str__ = str.__str__

class AllocationStatus(str, Enum):
    """Where a subject stands in a project's groups"""
    ASSIGNED = 'ASSIGNED'
    UNASSIGNED = 'UNASSIGNED'
    CONFLICT = 'CONFLICT'
    __str__ = str.__str__

class AnchorSpoke(str, Enum):
    """A kind of fact pinned to a coordinate anchor: what `CoordinateAnchorFilter.spokes` asks for"""
    MICROSCOPE = 'MICROSCOPE'
    RIG = 'RIG'
    MR = 'MR'
    CT = 'CT'
    EM = 'EM'
    ACQUISITION_WINDOW = 'ACQUISITION_WINDOW'
    ACQUISITION_METADATA = 'ACQUISITION_METADATA'
    OME_METADATA = 'OME_METADATA'
    VALUE_HISTOGRAM = 'VALUE_HISTOGRAM'
    CHANNEL_LABEL = 'CHANNEL_LABEL'
    POSITION_LABEL = 'POSITION_LABEL'
    MEANING = 'MEANING'
    SEGMENTATION = 'SEGMENTATION'
    DEFAULT_DISPLAY = 'DEFAULT_DISPLAY'
    PHASOR_HISTOGRAM = 'PHASOR_HISTOGRAM'
    PHASOR_CALIBRATION = 'PHASOR_CALIBRATION'
    __str__ = str.__str__

class AnnotationKind(str, Enum):
    """The physical unit used to express spatial dimensions, e.g. of pixel sizes or stage positions."""
    POINT = 'POINT'
    'A single point.'
    MULTI_POINT = 'MULTI_POINT'
    'A set of unconnected points drawn as one region, e.g. a counting click set. Vectors are the points themselves, in no particular order and with no connectivity implied.'
    LINE = 'LINE'
    'A straight line between two points.'
    PATH = 'PATH'
    'An open path defined by a sequence of connected points.'
    POLYGON = 'POLYGON'
    'A closed polygon defined by a sequence of vertices.'
    RECTANGLE = 'RECTANGLE'
    'An axis-aligned box across two axes, stored as the two opposite corners of its bounding box. Which two axes it spans is read from the coordinate system, not from this kind.'
    CUBE = 'CUBE'
    'An axis-aligned box across three axes, stored as the two opposite corners of its bounding box.'
    CIRCLE = 'CIRCLE'
    'A round shape across two axes with one radius. Vectors are the two opposite corners of its bounding box; the radius is half the (uniform by construction) extent.'
    ELLIPSE = 'ELLIPSE'
    "A round shape across two axes with a radius per axis. Vectors are the two opposite corners of its bounding box; each semi-axis is half that axis' extent."
    SPHERE = 'SPHERE'
    'A round shape across three axes with one radius. Vectors are the two opposite corners of its bounding box.'
    ELLIPSOID = 'ELLIPSOID'
    "A round shape across three axes with a radius per axis. Vectors are the two opposite corners of its bounding box; each semi-axis is half that axis' extent."
    __str__ = str.__str__

class AnnotationKindChoices(str, Enum):
    """No documentation"""
    POINT = 'POINT'
    MULTI_POINT = 'MULTI_POINT'
    LINE = 'LINE'
    PATH = 'PATH'
    POLYGON = 'POLYGON'
    RECTANGLE = 'RECTANGLE'
    CUBE = 'CUBE'
    CIRCLE = 'CIRCLE'
    ELLIPSE = 'ELLIPSE'
    SPHERE = 'SPHERE'
    ELLIPSOID = 'ELLIPSOID'
    __str__ = str.__str__

class AnnotationLensRelation(str, Enum):
    """How an annotation relates to a lens. One vocabulary for both directions: an annotation is in `annotations(filters: {relatedTo: {lens, relation}})` exactly when the lens is in `lenses(filters: {relatedTo: {annotation, relation}})`"""
    REACHABLE = 'REACHABLE'
    "Co-registered: the lens lives in a space the collection's drawing space composes into. Geometry is not compared."
    OVERLAPS = 'OVERLAPS'
    "Co-registered, and the shape's box meets the lens' extent in the nearest space both reach."
    INSIDE = 'INSIDE'
    "OVERLAPS, and the shape's box lies within the lens' extent on every axis both bound: all of the shape is in the lens. Decided on the box, so a shape that is inside but whose box (under a rotation) is not, reads as CROSSES_EDGE."
    CROSSES_EDGE = 'CROSSES_EDGE'
    "OVERLAPS but not INSIDE: part of the shape is outside the lens, e.g. a path cut off at a tile's edge."
    __str__ = str.__str__

class AnnotationRelation(str, Enum):
    """How a shape came from the shape it names in `derivedFrom`: the act, not the algorithm (that is the creating task's). A record of where a new shape came from -- editing a shape in place is its history, never a derivation"""
    REFINED = 'REFINED'
    'The same kind of shape, its geometry improved: a path smoothed or snapped to an edge, a polygon re-traced. The source must be of the same kind'
    CONVERTED = 'CONVERTED'
    "The same thing drawn as another kind: a rectangle as a polygon, a polygon's outline as a path, a path closed into a polygon. The source must be of a different kind"
    SPLIT = 'SPLIT'
    'One of several shapes cut out of the source. Its siblings name the same source'
    MERGED = 'MERGED'
    'One shape joined from several sources. Every source is named, each as MERGED, and there are at least two'
    __str__ = str.__str__

class ArrayDatasetSpec(str, Enum):
    """What a dataset structurally is, materialized from the axes of its intrinsic coordinate system at creation; an array lens answers the same vocabulary over the shape its slices cut out, so one plane of a stack is an IMAGE and one row of an image a TRACE. Specs stack: a 3D timelapse is VOLUME, TIMESERIES and MULTICHANNEL at once. Exactly one spatial member (SCALAR/PROFILE/IMAGE/VOLUME/HYPERVOLUME) ever holds; the others are modifiers: one per non-spatial axis type the dataset has more than one position along, and TRACE for a dataset that is a curve along one measured axis."""
    SCALAR = 'SCALAR'
    'No spatial extent: no SPACE axis with more than one position.'
    PROFILE = 'PROFILE'
    'One spatial axis with more than one position -- a line profile, a depth trace.'
    IMAGE = 'IMAGE'
    'Two spatial axes with more than one position each: a plane. The ordinary micrograph.'
    VOLUME = 'VOLUME'
    'Three spatial axes with more than one position each: a stack. A z axis of a single plane does not make one -- that dataset is an IMAGE.'
    HYPERVOLUME = 'HYPERVOLUME'
    'Four or more spatial axes with more than one position each.'
    TIMESERIES = 'TIMESERIES'
    'Carries a TIME axis of more than one frame -- a timelapse. A single-frame time axis does not count.'
    MULTICHANNEL = 'MULTICHANNEL'
    'Carries a CHANNEL axis of more than one channel. A one-channel axis does not count.'
    SPECTRAL = 'SPECTRAL'
    'Carries a SPECTRUM axis of more than one bin: a spectrally resolved acquisition, a lambda stack.'
    FLIM = 'FLIM'
    'Carries a MICROTIME axis of more than one bin: fluorescence-lifetime arrival-time bins.'
    DISPLACEMENT_FIELD = 'DISPLACEMENT_FIELD'
    'Carries a DISPLACEMENT axis of more than one component: the values are per-point offsets -- a flow field, a drift map, a deformation.'
    COORDINATE_FIELD = 'COORDINATE_FIELD'
    'Carries a COORDINATE axis of more than one component: the values are absolute positions -- a lookup map, the field of a FIELD edge. A scalar-valued array declares no such axis and is not one.'
    INDEXED = 'INDEXED'
    'Carries an INDEX axis of more than one position: an axis that enumerates -- objects, rows -- rather than measures. A stack of per-object crops, a per-object measurement.'
    TRACE = 'TRACE'
    "A curve: exactly one measured axis (SPACE, TIME, MICROTIME or SPECTRUM) with more than one position, and beside it at most one enumerating axis (CHANNEL or INDEX), one line per position. A line profile, a time trace, a decay, a spectrum -- what a chart draws whole as a TRACE layer. An image is not one, though a row of it is: that row is a lens, and the lens' own spec says so. Says nothing about placement: whether a given chart can draw it depends on what is registered."
    __str__ = str.__str__

class AxisType(str, Enum):
    """The semantic kind of an axis. Axes are declared in the order the data has them -- for an array, its store's dimension order; for a table, its coordinate columns as declared -- and no ordering by type is required of them: the time, channel and phasor axes are found by type rather than by position. What the render axes are derived from is the relative order of the SPACE axes, the last being x."""
    SPACE = 'SPACE'
    'A spatial axis. Unitless pixel indices in a pixel-grid system; carries a physical length unit in a unit-carrying system.'
    TIME = 'TIME'
    'A time axis. Frame indices in a pixel-grid system; carries a physical duration unit in a unit-carrying system.'
    CHANNEL = 'CHANNEL'
    'A categorical channel axis: its coordinates index acquisitions, not positions. Never downsampled.'
    COORDINATE = 'COORDINATE'
    'The value axis of a coordinate-valued array: its positions enumerate the components of an absolute output position. This is what makes the array readable as the `field` of a FIELD edge. A scalar-valued field (a label mask, whose one value is an object id) carries no value axis at all -- absent means scalar, and scalar means COORDINATE.'
    DISPLACEMENT = 'DISPLACEMENT'
    'The value axis of a displacement-valued array: its positions enumerate the components of a per-point OFFSET, where COORDINATE enumerates absolute positions. Stating it here rather than on the edge is deliberate: it is a property of the array, and an array that says it twice can disagree with itself.'
    MICROTIME = 'MICROTIME'
    'A FLIM arrival-time bin. Continuous, so a pyramid may re-bin it, and a phasor may be taken over it.'
    SPECTRUM = 'SPECTRUM'
    'A wavelength bin of a spectrally resolved acquisition. Continuous -- unlike a CHANNEL axis, whose coordinates index acquisitions rather than positions -- so a pyramid may re-bin it, and a phasor may be taken over it.'
    INDEX = 'INDEX'
    'An enumerating axis with no metric: an object id, a row number. It has no unit because there is nothing to measure — the distance between object 3 and object 4 means nothing.'
    VALUE = 'VALUE'
    "The direction values are drawn along. It exists only in a drawing space -- an annotation collection's -- so that a mark can sit at a height as well as a position: no dataset's grid, no table and no unit-carrying space has one, because what data *holds* is its values, not an axis of them. Always unitless: what a height measures is whatever the thing drawn beside it measures."
    CATEGORY = 'CATEGORY'
    "An enumerating axis whose positions are the values a column holds -- a condition, a genotype, a cluster id. It has no unit and no metric, exactly as an INDEX axis has none: nothing scales or offsets it, and a BY_DIMENSION passes it through with an IDENTITY part. The positions are not stored: they are whatever the values are. Never on an array's grid; declared on a coordinate system that enumerates by value."
    __str__ = str.__str__

class AxisValueKind(str, Enum):
    """How a value runs over the axes. CONSTANT: The same everywhere. LINEAR: In equal steps along one axis. LIST: One value per position, of one axis or several. PIECES: Another value for each part. LOOKUP: Read from an array dataset with the same axes. SUM: Several of them added, each along its own axes"""
    CONSTANT = 'CONSTANT'
    LINEAR = 'LINEAR'
    LIST = 'LIST'
    PIECES = 'PIECES'
    LOOKUP = 'LOOKUP'
    SUM = 'SUM'
    __str__ = str.__str__

class BarcodeSymbology(str, Enum):
    """How a label's code is drawn: DATA_MATRIX (ECC 200, the smallest: tubes), QR"""
    DATA_MATRIX = 'DATA_MATRIX'
    QR = 'QR'
    __str__ = str.__str__

class BehaviourType(str, Enum):
    """What a kind does, the same for every one of its entities or different for each (then a column holds each one's own): FLUORESCES (its peaks), STAINS (its absorbance, stain vector), BINDS a kind (affinity: antibody to antigen), BEARS a kind (covalent: conjugate to dye, antibody to its IgG; a reporter mouse its YFP, or, where it is known, the DNA encoding it), ENCODES a kind (DNA or RNA: the protein or RNA made from it), EXPIRES (a day), RELATES, STORABLE (how kept), ORDERABLE (a vendor's offer), QUANTIFIED (each one's starting amount, drawn from by uses), IDENTIFIABLE (a person: named by pseudonym), BARCODED (each carries a code on its label)"""
    FLUORESCES = 'FLUORESCES'
    STAINS = 'STAINS'
    BINDS = 'BINDS'
    BEARS = 'BEARS'
    ENCODES = 'ENCODES'
    EXPIRES = 'EXPIRES'
    RELATES = 'RELATES'
    STORABLE = 'STORABLE'
    ORDERABLE = 'ORDERABLE'
    QUANTIFIED = 'QUANTIFIED'
    IDENTIFIABLE = 'IDENTIFIABLE'
    BARCODED = 'BARCODED'
    __str__ = str.__str__

class Blending(str, Enum):
    """The blending mode used to combine multiple channels or layers into a composite image."""
    ADDITIVE = 'ADDITIVE'
    'Additive blending, where the color values of overlapping layers are summed.'
    MULTIPLICATIVE = 'MULTIPLICATIVE'
    'Multiplicative blending, where the color values of overlapping layers are multiplied.'
    NORMAL = 'NORMAL'
    'Alpha-over compositing: the layer is blended over the layers below using its opacity.'
    __str__ = str.__str__

class BlendingChoices(str, Enum):
    """No documentation"""
    ADDITIVE = 'ADDITIVE'
    MULTIPLICATIVE = 'MULTIPLICATIVE'
    NORMAL = 'NORMAL'
    __str__ = str.__str__

class BlindHide(str, Enum):
    """How much of a protocol's events a blinded user sees"""
    USED = 'USED'
    ALL = 'ALL'
    __str__ = str.__str__

class BlockKind(str, Enum):
    """A kind of block. LOOP: Repeats what is in it, over axes or a number of times. HOLD: Settings that were kept while everything in it ran, or for a time. READ: A detector making data. BLOCK: Only groups what is in it. RECONSTRUCTION: Around the reads that axes of the dataset were calculated from: the lines of an MR scan, the angles of a CT, the stripes of a SIM. ROUTINE: Something that worked by itself: with nothing in it, it ran once, as an autofocus does; else it kept running while everything in it ran, as a focus lock does. What it did is a description, and nothing is worked out from it"""
    LOOP = 'LOOP'
    HOLD = 'HOLD'
    READ = 'READ'
    BLOCK = 'BLOCK'
    RECONSTRUCTION = 'RECONSTRUCTION'
    ROUTINE = 'ROUTINE'
    __str__ = str.__str__

class BlockOrder(str, Enum):
    """How the blocks in a block ran. IN_TURN: One after the other, as listed. TOGETHER: At the same time. UNKNOWN: Nobody said"""
    IN_TURN = 'IN_TURN'
    TOGETHER = 'TOGETHER'
    UNKNOWN = 'UNKNOWN'
    __str__ = str.__str__

class BootstrapLayerKind(str, Enum):
    """The render recipe an image layer carries: which default graph createSceneFromCoordinateSystem builds, via `ScenePolicyInput.kind`."""
    RGB = 'RGB'
    'Composite three channels as red, green and blue in a single layer -- a photograph, a brightfield slide. Never inferred from *shape*: a flat three-channel image is a three-marker fluorescence acquisition far more often than a photograph, and the two cannot be told apart that way. It is inferred from what ingest recorded -- three channels labelled red, green and blue (whose order then decides the components), or a source file that is a PNG or a JPEG -- so pass it for a photograph nothing recorded. Every other recipe gives each channel a layer of its own; this one keeps them together, because red, green and blue are components of one picture.'
    INTENSITY = 'INTENSITY'
    'One additively-blended INTENSITY layer per channel, each with its own colormap, order and visibility (a single grey layer when there is one channel). The fluorescence default, and the fallback when nothing else is inferred.'
    VOLUME = 'VOLUME'
    'One INTENSITY layer per channel as above, each with `projectionMode` set to MIP. Inferred when the dataset has a z axis with more than one plane. The one member with no `LayerKind` of its own: a projection is a setting on one channel, not a kind of layer.'
    LABEL = 'LABEL'
    'A single categorical source mapping discrete integer labels to distinct colors. Never inferred from structure -- nothing about an array distinguishes a label map from an image -- so it comes either from a derivation declared CATEGORIZED or from stating it outright.'
    VECTOR = 'VECTOR'
    "A single VECTOR layer drawing the dataset's vectors as glyphs. Inferred whenever the dataset carries a DISPLACEMENT value axis -- like LABEL's CATEGORIZED edge, that axis type is something an author stated rather than a shape to guess from, so the inference is reading a declaration back. There are no channels to peel: the value axis's positions are components of one offset, not signals to layer separately."
    __str__ = str.__str__

class BoundSide(str, Enum):
    """Which side of a box a BOUND column holds, in level-0 voxels of the keying mask: MIN inclusive, MAX exclusive (slice bounds)"""
    MIN = 'MIN'
    MAX = 'MAX'
    __str__ = str.__str__

class ChannelEvidence(str, Enum):
    """Where a channel fact comes from: ASSERTED (a stored mention), NAME (its label), SPECTRUM (its wavelengths against the sample's fluorophores), TRANSMITTED (a transmitted-light channel: the stains on the sample), DERIVED (the reagents that carried its fluorophore)"""
    ASSERTED = 'ASSERTED'
    NAME = 'NAME'
    SPECTRUM = 'SPECTRUM'
    TRANSMITTED = 'TRANSMITTED'
    DERIVED = 'DERIVED'
    __str__ = str.__str__

class ChannelKind(str, Enum):
    """No documentation"""
    FREE_SPACE = 'FREE_SPACE'
    FIBER_SM = 'FIBER_SM'
    FIBER_MM = 'FIBER_MM'
    WAVEGUIDE = 'WAVEGUIDE'
    __str__ = str.__str__

class ChartLayerKind(str, Enum):
    """The kind of a chart layer, which says what it reads -- never how it looks. Three are laid along the chart's world axis by the graph: TRACE reads an array along one axis, SERIES one value column of a table along its coordinate, ANNOTATION drawn marks. Two are drawn by their values, their rows placed in the chart's world: POINTS at two or three columns (a scatter), DISTRIBUTION summarising one column (a histogram, a box), once per value of a grouping column. One chart may hold both. A line, markers, a histogram or a box is `ChartMark`, a setting on the layer."""
    TRACE = 'TRACE'
    SERIES = 'SERIES'
    ANNOTATION = 'ANNOTATION'
    POINTS = 'POINTS'
    DISTRIBUTION = 'DISTRIBUTION'
    __str__ = str.__str__

class ChartLayerKindChoices(str, Enum):
    """No documentation"""
    TRACE = 'TRACE'
    SERIES = 'SERIES'
    ANNOTATION = 'ANNOTATION'
    POINTS = 'POINTS'
    DISTRIBUTION = 'DISTRIBUTION'
    __str__ = str.__str__

class ChartLayout(str, Enum):
    """How a chart's layers share the screen, remembered with the chart. STACKED: one row (an along-axis layer) or one panel (a value layer) per layer, each on its own scale. SHARED: layers measuring the same thing overlaid on one scale -- along the axis, the same value unit; by their values, one kind, one mark and the same x and y units -- and the rest beside them. OVERLAY: every along-axis layer in one plot, each on its own scale; value layers lay out as SHARED, since there a layer's scale is its axis"""
    STACKED = 'STACKED'
    SHARED = 'SHARED'
    OVERLAY = 'OVERLAY'
    __str__ = str.__str__

class ChartMark(str, Enum):
    """How a layer is drawn. A look, not a kind: changing it changes nothing about what the layer reads. A trace or a series is a LINE, MARKERS, both or STEPS; points are MARKERS or a LINE through them in row order sorted along x; a distribution is a HISTOGRAM or a BOX."""
    LINE = 'LINE'
    MARKERS = 'MARKERS'
    LINE_MARKERS = 'LINE_MARKERS'
    STEPS = 'STEPS'
    HISTOGRAM = 'HISTOGRAM'
    BOX = 'BOX'
    __str__ = str.__str__

class ChartMarkerShape(str, Enum):
    """The symbol each marker is drawn as. A look: it changes nothing about what the layer reads"""
    CIRCLE = 'CIRCLE'
    SQUARE = 'SQUARE'
    TRIANGLE = 'TRIANGLE'
    DIAMOND = 'DIAMOND'
    CROSS = 'CROSS'
    PLUS = 'PLUS'
    __str__ = str.__str__

class ClaimKind(str, Enum):
    """What a machine claims. PIXEL_SIZE: A detector's pixel at the sample, along x. PINHOLE_AIRY: A pinhole's diameter in Airy units. INCIDENCE_ANGLE: How steeply the light met the sample, off the optical axis. SHEET_THICKNESS: How thick it lit the sample. FIELD_WIDTH: How wide it lit the sample. STRIPE_PERIOD: From one stripe to the next, at the sample. MAGNIFICATION: The nominal magnification of a lens. DEFOCUS: How far out of focus it was; negative is underfocus. WORKING_DISTANCE: From the lens to where it was in focus. CONVERGENCE_ANGLE: The half-angle of the beam's cone at the specimen. CAMERA_LENGTH: The camera length of a diffraction pattern. INNER_COLLECTION_ANGLE: The smallest scattering angle a detector collected. OUTER_COLLECTION_ANGLE: The largest. DOSE: The electrons the specimen took, e.g. '40 e/angstrom**2'. DOSE_RATE: The same per time, e.g. '5 e/angstrom**2/s'. CT_DOSE_INDEX: The volume CT dose index (CTDIvol), e.g. '12 mGy'. TUBE_CHARGE: The tube current-time product, e.g. '125 mA*s'. DOSE_LENGTH_PRODUCT: The dose along the whole scan, e.g. '500 mGy*cm'. PITCH: A spiral's pitch factor: table feed per rotation over the total collimation. ROW_WIDTH: How wide one row of a detector was, at the axis it turned around. COLLIMATION: How wide all the rows it used were together, there. SLICE_THICKNESS: The nominal thickness of a slice, of a section that was cut or milled, or of what a pulse excited: a slice or a slab. Not from one slice to the next. SERIES_RESISTANCE: Between a pipette and the inside of its cell, e.g. '12 Mohm'. FLIP_ANGLE: How far an MR pulse tipped the magnetization, as it was asked for. MULTIBAND_FACTOR: How many slices a pulse excited at once. SELECTS: What a pulse excited alone: WATER, FAT. B_VALUE: How strongly gradients weighted diffusion, e.g. '1000 s/mm**2'. '0 s/mm**2': not at all. VELOCITY_ENCODING: The speed that turns the phase by half a turn, e.g. '150 cm/s'. FLOW_COMPENSATED: Whether steady flow left no trace. TRAJECTORY: The path through the frequencies: RECTILINEAR, RADIAL, SPIRAL. PIXEL_BANDWIDTH: The readout bandwidth per pixel, e.g. '240 Hz'. SAR: What an MR scanner's pulses heated, e.g. '0.1 W/kg'; `of` says which part of the body. B1_RMS: How strong its pulses were over time, e.g. '1.5 uT'. DB_DT: How fast its gradients changed the field, e.g. '10 T/s'. SEQUENCE: Which sequence it says it played, by any of its names, e.g. 'tfl3d1_16ns' or 'gradient echo': what was really played are the blocks. ACQUISITION_MODE: How the machine says it worked: TEM, STEM, SEM, SEQUENCED, SPIRAL, CONSTANT_ANGLE, STATIONARY, FREE. OTHER: Whatever its `name` says"""
    PIXEL_SIZE = 'PIXEL_SIZE'
    PINHOLE_AIRY = 'PINHOLE_AIRY'
    INCIDENCE_ANGLE = 'INCIDENCE_ANGLE'
    SHEET_THICKNESS = 'SHEET_THICKNESS'
    FIELD_WIDTH = 'FIELD_WIDTH'
    STRIPE_PERIOD = 'STRIPE_PERIOD'
    MAGNIFICATION = 'MAGNIFICATION'
    DEFOCUS = 'DEFOCUS'
    WORKING_DISTANCE = 'WORKING_DISTANCE'
    CONVERGENCE_ANGLE = 'CONVERGENCE_ANGLE'
    CAMERA_LENGTH = 'CAMERA_LENGTH'
    INNER_COLLECTION_ANGLE = 'INNER_COLLECTION_ANGLE'
    OUTER_COLLECTION_ANGLE = 'OUTER_COLLECTION_ANGLE'
    DOSE = 'DOSE'
    DOSE_RATE = 'DOSE_RATE'
    CT_DOSE_INDEX = 'CT_DOSE_INDEX'
    TUBE_CHARGE = 'TUBE_CHARGE'
    DOSE_LENGTH_PRODUCT = 'DOSE_LENGTH_PRODUCT'
    PITCH = 'PITCH'
    ROW_WIDTH = 'ROW_WIDTH'
    COLLIMATION = 'COLLIMATION'
    SLICE_THICKNESS = 'SLICE_THICKNESS'
    SERIES_RESISTANCE = 'SERIES_RESISTANCE'
    FLIP_ANGLE = 'FLIP_ANGLE'
    MULTIBAND_FACTOR = 'MULTIBAND_FACTOR'
    SELECTS = 'SELECTS'
    B_VALUE = 'B_VALUE'
    VELOCITY_ENCODING = 'VELOCITY_ENCODING'
    FLOW_COMPENSATED = 'FLOW_COMPENSATED'
    TRAJECTORY = 'TRAJECTORY'
    PIXEL_BANDWIDTH = 'PIXEL_BANDWIDTH'
    SAR = 'SAR'
    B1_RMS = 'B1_RMS'
    DB_DT = 'DB_DT'
    SEQUENCE = 'SEQUENCE'
    ACQUISITION_MODE = 'ACQUISITION_MODE'
    OTHER = 'OTHER'
    __str__ = str.__str__

class ClampMode(str, Enum):
    """Which quantity the amplifier controlled: the potential (voltage clamp), the current (current clamp), or nothing at all (I=0)"""
    VOLTAGE_CLAMP = 'VOLTAGE_CLAMP'
    CURRENT_CLAMP = 'CURRENT_CLAMP'
    ZERO_CURRENT = 'ZERO_CURRENT'
    __str__ = str.__str__

class ClassVerb(str, Enum):
    """What a class mention says about its kind"""
    LABELS = 'LABELS'
    CLASSIFIES = 'CLASSIFIES'
    DETECTS = 'DETECTS'
    __str__ = str.__str__

class CoilType(str, Enum):
    """How a coil is built, as DICOM's Receive (0018,9043) and Transmit Coil Type (0018,9051) name it"""
    BODY = 'BODY'
    VOLUME = 'VOLUME'
    SURFACE = 'SURFACE'
    MULTICOIL = 'MULTICOIL'
    EXTREMITY = 'EXTREMITY'
    __str__ = str.__str__

class ColorMap(str, Enum):
    """The color space format used to interpret color component values."""
    VIRIDIS = 'VIRIDIS'
    'The perceptually uniform viridis colormap, ranging from dark purple to yellow.'
    PLASMA = 'PLASMA'
    'The perceptually uniform plasma colormap, ranging from dark blue to yellow.'
    INFERNO = 'INFERNO'
    'The perceptually uniform inferno colormap, ranging from black through red to yellow.'
    MAGMA = 'MAGMA'
    'The perceptually uniform magma colormap, ranging from black through purple to light yellow.'
    RED = 'RED'
    'A monochromatic colormap from black to pure red.'
    GREEN = 'GREEN'
    'A monochromatic colormap from black to pure green.'
    BLUE = 'BLUE'
    'A monochromatic colormap from black to pure blue.'
    INTENSITY = 'INTENSITY'
    'A grayscale colormap mapping intensity values directly to brightness.'
    CYAN = 'CYAN'
    'A monochromatic colormap from black to cyan.'
    MAGENTA = 'MAGENTA'
    'A monochromatic colormap from black to magenta.'
    YELLOW = 'YELLOW'
    'A monochromatic colormap from black to yellow.'
    BLACK = 'BLACK'
    'A colormap rendering all values as black.'
    WHITE = 'WHITE'
    'A monochromatic colormap from black to white.'
    ORANGE = 'ORANGE'
    'A monochromatic colormap from black to orange.'
    PURPLE = 'PURPLE'
    'A monochromatic colormap from black to purple.'
    PINK = 'PINK'
    'A monochromatic colormap from black to pink.'
    BROWN = 'BROWN'
    'A monochromatic colormap from black to brown.'
    GREY = 'GREY'
    'A grayscale colormap from black to white.'
    RAINBOW = 'RAINBOW'
    'A multi-hue rainbow colormap cycling through the visible spectrum.'
    SPECTRAL = 'SPECTRAL'
    'A diverging colormap spanning the spectral colors from red to blue.'
    COOL = 'COOL'
    'A colormap of cool tones ranging from cyan to magenta.'
    WARM = 'WARM'
    'A colormap of warm tones ranging from yellow to red.'
    HUES = 'HUES'
    'Qualitative. A colour per distinct value, scattered around the hue wheel by the golden ratio so consecutive classes land far apart. The default categorical palette, and the one the id hash itself paints with.'
    DISTINCT = 'DISTINCT'
    'Qualitative. The hue scatter with saturation and value tiered by rank as well, so two classes that happen to land on nearby hues still separate -- a palette-free take on glasbey. Reach for it when a mask has many classes.'
    PASTEL = 'PASTEL'
    'Qualitative. The hue scatter at low saturation, for a colouring meant to sit under something else rather than carry the picture.'
    VIVID = 'VIVID'
    'Qualitative. The hue scatter at full saturation, for a colouring meant to carry the picture.'
    __str__ = str.__str__

class ColorSourceKind(str, Enum):
    """Which sort of source a colouring reads its value from: the discriminator of `LabelColorByInput`, `MeshColorByInput` and `NetworkColorByInput`. Three members, because there are three ways a set of ids reaches a number -- a column of a table they key into, one slice of a sparse matrix they index, or (for a network alone) a per-node value the collection itself carries. Flat with a discriminator rather than an input union, which GraphQL has no such thing as; the fields the other members read are refused rather than ignored. GRAPH is valid only where the source has per-node values to read, which today means a network layer"""
    COLUMN = 'COLUMN'
    "A column of a table the source's ids key into, reached by `table`, `column` and any `joinPath`. Every colouring written before sparse datasets existed is one of these, which is why it is the default."
    SPARSE = 'SPARSE'
    "One slice of a sparse matrix the source's ids index, reached by `lens`: a sparse lens whose windows pin one position on every axis the matrix identifies itself by. Always measured: a slice is a value per object, so it takes a colormap and never a class map."
    GRAPH = 'GRAPH'
    "A per-node value the network collection itself carries, reached by `attribute` -- a name its manifest declares (Strahler order, degree, depth, component, a writer's own column), or `radius` when the encoding carries one. Computed once on the full level-0 graph and only ever subset, so the value is the same at every level a node survives to. Always measured, per node rather than per object; `target` says whether it paints nodes or edges."
    __str__ = str.__str__

class ColumnControl(str, Enum):
    """Which kind of control a column admits, derived from its declared role. The one split that decides how a value becomes a colour and how it is filtered -- published here so a picker renders the control the write path will actually accept."""
    MEASURE = 'MEASURE'
    'The values are measured and ordered, so they take a colormap over their range and a `min`/`max` bound. Roles COORDINATE and ATTRIBUTE.'
    CATEGORICAL = 'CATEGORICAL'
    'The values name things rather than measuring them, so they take an explicit value-to-colour map and a `values` set. A colormap or a bound over them would impose an order they do not have. Roles ID, TRACK_ID, LABEL, COLOR, PARENT and BOUND.'
    __str__ = str.__str__

class ColumnPosition(str, Enum):
    """Where in an electron column a part acts. CONDENSER: Before the specimen. OBJECTIVE: At it. PROJECTOR: Behind it"""
    CONDENSER = 'CONDENSER'
    OBJECTIVE = 'OBJECTIVE'
    PROJECTOR = 'PROJECTOR'
    __str__ = str.__str__

class ColumnRole(str, Enum):
    """What a table dataset's column is for: a coordinate that places the row, or data hanging off it."""
    COORDINATE = 'COORDINATE'
    "A spatial or temporal column whose values are coordinates. The coordinate columns become the axes of the table's own coordinate system, which is what makes the table placeable."
    ATTRIBUTE = 'ATTRIBUTE'
    'A measurement or property column — area, an intensity, a marker level. Data only; it does not place the row.'
    ID = 'ID'
    'A per-row identifier.'
    TRACK_ID = 'TRACK_ID'
    'Groups rows into a trajectory. Required to render a table as tracks.'
    GROUP_ID = 'GROUP_ID'
    'Groups rows into one connected object — the nodes of one traced arbor, the points of one cluster. Distinct from TRACK_ID, which means a trajectory: a branching tree is not one, and a table that grouped by TRACK_ID would be claiming an order its rows do not have.'
    LABEL = 'LABEL'
    'A per-row text label.'
    COLOR = 'COLOR'
    'A per-row color, or a value a layer colors the rows by.'
    PARENT = 'PARENT'
    "The row's parent, named by the table's row key (its one INDEX coordinate column, else its ID column) and of the same type; null for a root. Makes the table a tree (an atlas's structures, a lineage). The server never reads it: callers walk it."
    BOUND = 'BOUND'
    "One side of the row's box along one axis of the mask keying the table (`bounds`), in its level-0 voxels: MIN inclusive, MAX exclusive. Paired per axis; together they say where each label lies, so a client crops to it."
    __str__ = str.__str__

class Combination(str, Enum):
    """How several reads became one value. SUM: Added up. MEAN: Averaged. MAX: The largest was kept. ROOT_SUM_OF_SQUARES: The root of their squares added up, as for the coils of an MR scanner. ADAPTIVE: Added up, each weighted by how well it heard that place. Where no value is of one read at all, a RECONSTRUCTION is around them"""
    SUM = 'SUM'
    MEAN = 'MEAN'
    MAX = 'MAX'
    ROOT_SUM_OF_SQUARES = 'ROOT_SUM_OF_SQUARES'
    ADAPTIVE = 'ADAPTIVE'
    __str__ = str.__str__

class CreatableTransformKind(str, Enum):
    """The kind of a transformation a client can author directly: the discriminator of `TransformInput`. SEQUENCE is absent on purpose -- it is the edge the ingest writes with its steps (pyramid levels, stepped lenses), never authored."""
    IDENTITY = 'IDENTITY'
    'The identity map. Input and output coordinates are the same, so it takes no parameters.'
    SCALE = 'SCALE'
    'A per-axis multiplication. Takes `scale`, one entry per input axis.'
    TRANSLATION = 'TRANSLATION'
    'A per-axis offset. Takes `translation`, one entry per input axis.'
    MAP_AXIS = 'MAP_AXIS'
    'A permutation of axes, mapping each input axis to an output axis by name. Takes `inputAxes` and `outputAxes`; the matrix is synthesized from them.'
    AFFINE = 'AFFINE'
    'A general affine map. Takes `affine`, an M x (N+1) matrix with rows outermost.'
    ROTATION = 'ROTATION'
    'A rotation. Takes `affine`: the orthonormal matrix, in the same layout an AFFINE uses.'
    BY_DIMENSION = 'BY_DIMENSION'
    'Parts side by side over named axes. Takes `parts`, each naming its `inputAxes` and `outputAxes` and mapping them by one `PartKind`; the axes no part names it says nothing about.'
    UNMAPPABLE = 'UNMAPPABLE'
    'A declared NON-correspondence: no point of either space maps to a point of the other. Takes only an optional `reason`.'
    __str__ = str.__str__

class CtAcquisitionKind(str, Enum):
    """How the gantry and table moved during the scan, as DICOM `AcquisitionType` (0018,9302) names it"""
    SEQUENCED = 'SEQUENCED'
    SPIRAL = 'SPIRAL'
    CONSTANT_ANGLE = 'CONSTANT_ANGLE'
    STATIONARY = 'STATIONARY'
    FREE = 'FREE'
    __str__ = str.__str__

class DerivationSourceKind(str, Enum):
    """Which kind of thing a derivation names as the source its data was computed from: the discriminator of `DerivedFromInput`. The edge itself is the same whichever is chosen -- child space in, source space out -- so a table named as TABLE_DATASET and the same table named as COORDINATE_SYSTEM write the identical row; the read side reports what lives at the far end through `CoordinateSystem.residents`, not which member was used to say it"""
    LENS = 'LENS'
    "A lens of any kind but a network or sparse lens, and the one path every other arm resolves to: a container arm names the container's whole lens. A crop's own edge back to its dataset already carries the crop, so pointing at it gets the rest of the chain for free."
    DATASET = 'DATASET'
    'An array dataset as a whole: its whole lens, through its intrinsic pixel grid. The same source as LENS on that lens, and refused beside it.'
    TABLE_DATASET = 'TABLE_DATASET'
    'A table dataset, through the space its coordinate columns declare -- the direction an image reconstructed from a table of SMLM localizations is derived. A table with no coordinate columns enumerates objects rather than places them, and its only honest edge is UNMAPPABLE.'
    MESH_COLLECTION = 'MESH_COLLECTION'
    'A mesh collection, through its vertex coordinate system.'
    ANNOTATION_COLLECTION = 'ANNOTATION_COLLECTION'
    'An annotation collection, through the space its shapes are drawn in.'
    ANNOTATION = 'ANNOTATION'
    "One shape of an annotation collection: the data was computed along it or within it -- a crop to an ROI, an image straightened along a path. The ANNOTATION_COLLECTION arm on the shape's collection, and which shape: the edge lands in the collection's drawing space and carries the annotation, so two shapes of one collection are two sources. Usually named second, behind the lens the pixels came from, and usually without a transform: the shape is why the data is what it is, not where it sits."
    MESH_OBJECT = 'MESH_OBJECT'
    "One object of a mesh collection: the data was computed from that one surface -- a crop to a cell's mesh, measurements over one organelle. The MESH_COLLECTION arm on the collection, and which object: the edge lands in the collection's vertex space and carries the object's id (the catalog's `object_id`), so two objects of one collection are two sources. What `meshObject(...).derivedResidents` reads back."
    COORDINATE_SYSTEM = 'COORDINATE_SYSTEM'
    'A coordinate system directly, when the source is a space rather than a container -- a physical space, or a world.'
    __str__ = str.__str__

class DerivedPick(str, Enum):
    """Which pairs `derivedPairs` keeps when one source has several matches"""
    ALL = 'ALL'
    'Every match: a source with n matches is n pairs'
    LATEST = 'LATEST'
    'The newest match per source'
    EARLIEST = 'EARLIEST'
    'The oldest match per source'
    ONLY = 'ONLY'
    'Exactly one match per source; several refuse the query, naming those sources'
    __str__ = str.__str__

class DerivedSource(str, Enum):
    """Where a value came from. PATH: Calculated from the light path. STATED: From what the machine stated. IMAGE_SCALE: From the image's own scale"""
    PATH = 'PATH'
    STATED = 'STATED'
    IMAGE_SCALE = 'IMAGE_SCALE'
    __str__ = str.__str__

class DescriptorOperator(str, Enum):
    """How a descriptor constraint compares the object's value with the stated one. The operators a rekuest port's `requires` and `provides` are written in, with the same meaning."""
    EQUALS = 'EQUALS'
    MATCHES = 'MATCHES'
    NOT_EQUALS = 'NOT_EQUALS'
    GTE = 'GTE'
    LTE = 'LTE'
    EXISTS = 'EXISTS'
    CONTAINS = 'CONTAINS'
    IN = 'IN'
    NOT_IN = 'NOT_IN'
    __str__ = str.__str__

class DetectorMode(str, Enum):
    """What makes a detector report. INTEGRATING: It adds up what arrived, and is read out. COUNTING: It counts photons or electrons one by one. CHANGES: Each pixel reports by itself, when what it sees gets brighter or darker: an event camera"""
    INTEGRATING = 'INTEGRATING'
    COUNTING = 'COUNTING'
    CHANGES = 'CHANGES'
    __str__ = str.__str__

class DetectorType(str, Enum):
    """How a detector turns what hits it into a signal. DIRECT_ELECTRON: Electrons hit the chip itself. SCINTILLATOR_CAMERA: A screen makes light of them, which a camera sees. SCINTILLATOR: The same, read as one. SEMICONDUCTOR: What hits it frees charges in it. FILM: It blackens. FLAT_PANEL: A large plate of pixels, for X-rays"""
    DIRECT_ELECTRON = 'DIRECT_ELECTRON'
    SCINTILLATOR_CAMERA = 'SCINTILLATOR_CAMERA'
    SCINTILLATOR = 'SCINTILLATOR'
    SEMICONDUCTOR = 'SEMICONDUCTOR'
    FILM = 'FILM'
    FLAT_PANEL = 'FLAT_PANEL'
    __str__ = str.__str__

class Easing(str, Enum):
    """How a viewer eases the camera along the travel into an animation waypoint."""
    LINEAR = 'LINEAR'
    'Constant speed the whole way. Right for a leg in the middle of a continuous move, where an ease would read as a stutter.'
    EASE_IN = 'EASE_IN'
    'Start slow, arrive at full speed. Right for the first leg, pulling away from rest.'
    EASE_OUT = 'EASE_OUT'
    'Start at full speed, arrive slowly. Right for the last leg, settling onto the final pose.'
    EASE_IN_OUT = 'EASE_IN_OUT'
    'Slow at both ends, quick in the middle. The default: it reads as deliberate on a leg that stands alone.'
    __str__ = str.__str__

class ElectrodeType(str, Enum):
    """What sort of electrode it is. PATCH_PIPETTE: Glass, sealed to a membrane. SHARP: Glass, pushed through it. FIELD: One contact outside the cells. PROBE: A shank with many contacts. ARRAY: Contacts in the bottom of a dish. REFERENCE: What the others are measured against"""
    PATCH_PIPETTE = 'PATCH_PIPETTE'
    SHARP = 'SHARP'
    FIELD = 'FIELD'
    PROBE = 'PROBE'
    ARRAY = 'ARRAY'
    REFERENCE = 'REFERENCE'
    __str__ = str.__str__

class ElementKind(str, Enum):
    """No documentation"""
    LASER = 'LASER'
    PINHOLE = 'PINHOLE'
    LAMP = 'LAMP'
    OTHER_SOURCE = 'OTHER_SOURCE'
    DETECTOR = 'DETECTOR'
    CCD = 'CCD'
    MIRROR = 'MIRROR'
    BEAM_SPLITTER = 'BEAM_SPLITTER'
    LENS = 'LENS'
    OBJECTIVE = 'OBJECTIVE'
    FILTER = 'FILTER'
    POLARIZER = 'POLARIZER'
    WAVEPLATE = 'WAVEPLATE'
    APERTURE = 'APERTURE'
    SHUTTER = 'SHUTTER'
    SAMPLE = 'SAMPLE'
    OTHER = 'OTHER'
    CUSTOM = 'CUSTOM'
    __str__ = str.__str__

class EmAberration(str, Enum):
    """What a corrector takes away"""
    SPHERICAL = 'SPHERICAL'
    CHROMATIC = 'CHROMATIC'
    __str__ = str.__str__

class EmComponentKind(str, Enum):
    """What a part of an electron microscope does to the beam"""
    MICROSCOPE = 'MICROSCOPE'
    SOURCE = 'SOURCE'
    LENS = 'LENS'
    APERTURE = 'APERTURE'
    CORRECTOR = 'CORRECTOR'
    MONOCHROMATOR = 'MONOCHROMATOR'
    ENERGY_FILTER = 'ENERGY_FILTER'
    PHASE_PLATE = 'PHASE_PLATE'
    DETECTOR = 'DETECTOR'
    STAGE = 'STAGE'
    ION_COLUMN = 'ION_COLUMN'
    CUSTOM = 'CUSTOM'
    __str__ = str.__str__

class EmDetectorType(str, Enum):
    """How a detector turns what hits it into a signal"""
    DIRECT_ELECTRON = 'DIRECT_ELECTRON'
    SCINTILLATOR_CAMERA = 'SCINTILLATOR_CAMERA'
    SCINTILLATOR = 'SCINTILLATOR'
    SEMICONDUCTOR = 'SEMICONDUCTOR'
    XRAY = 'XRAY'
    FILM = 'FILM'
    __str__ = str.__str__

class EmEmitterType(str, Enum):
    """How a source frees its electrons"""
    THERMIONIC = 'THERMIONIC'
    SCHOTTKY = 'SCHOTTKY'
    COLD_FIELD = 'COLD_FIELD'
    __str__ = str.__str__

class EmLensRole(str, Enum):
    """Where in the column a lens acts"""
    CONDENSER = 'CONDENSER'
    OBJECTIVE = 'OBJECTIVE'
    PROJECTOR = 'PROJECTOR'
    __str__ = str.__str__

class EmMode(str, Enum):
    """How the beam meets the specimen: TEM floods it, STEM scans a probe and reads what passes through, SEM scans a probe and reads what comes back"""
    TEM = 'TEM'
    STEM = 'STEM'
    SEM = 'SEM'
    __str__ = str.__str__

class EmRemovalMethod(str, Enum):
    """How a volume's sections were taken: milled or cut off the block face that is imaged, or cut first and imaged as sections"""
    ION_BEAM = 'ION_BEAM'
    BLOCK_FACE = 'BLOCK_FACE'
    SERIAL_SECTIONS = 'SERIAL_SECTIONS'
    __str__ = str.__str__

class EmSignal(str, Enum):
    """What a detector heard. The angles a STEM image was collected between tell bright field from dark field"""
    TRANSMITTED = 'TRANSMITTED'
    BRIGHT_FIELD = 'BRIGHT_FIELD'
    DARK_FIELD = 'DARK_FIELD'
    HIGH_ANGLE_DARK_FIELD = 'HIGH_ANGLE_DARK_FIELD'
    DIFFRACTION = 'DIFFRACTION'
    ENERGY_LOSS = 'ENERGY_LOSS'
    SECONDARY = 'SECONDARY'
    BACKSCATTERED = 'BACKSCATTERED'
    XRAY = 'XRAY'
    CATHODOLUMINESCENCE = 'CATHODOLUMINESCENCE'
    SPECIMEN_CURRENT = 'SPECIMEN_CURRENT'
    __str__ = str.__str__

class EmitterType(str, Enum):
    """How a source frees its electrons"""
    THERMIONIC = 'THERMIONIC'
    SCHOTTKY = 'SCHOTTKY'
    COLD_FIELD = 'COLD_FIELD'
    __str__ = str.__str__

class EntityGraphEdgeKind(str, Enum):
    """What an entity graph edge says: PART_OF (part to whole), RELATION (source to target), PARTICIPATES (entity to event), MENTIONS (entity to the data about it), MADE_FROM (what an event made to what it was made from: a slice to its brain, a pup to its parents), CONTINUES (one event of an entity's life to its next; only when asked for in `include`)"""
    PART_OF = 'PART_OF'
    RELATION = 'RELATION'
    PARTICIPATES = 'PARTICIPATES'
    MENTIONS = 'MENTIONS'
    MADE_FROM = 'MADE_FROM'
    CONTINUES = 'CONTINUES'
    __str__ = str.__str__

class EntityGraphLineage(str, Enum):
    """Which way PART_OF and MADE_FROM are followed: DOWN (its parts, what was made from it: its lifetime on), UP (what it is part of and made from), BOTH"""
    UP = 'UP'
    DOWN = 'DOWN'
    BOTH = 'BOTH'
    __str__ = str.__str__

class EntityGraphNodeKind(str, Enum):
    """What an entity graph node is: a thing, an event, or data (walk on with `lineage`)"""
    ENTITY = 'ENTITY'
    EVENT = 'EVENT'
    DATA = 'DATA'
    __str__ = str.__str__

class EntityGraphRootKind(str, Enum):
    """What an entity graph starts from"""
    ENTITY = 'ENTITY'
    EVENT = 'EVENT'
    PROJECT = 'PROJECT'
    __str__ = str.__str__

class EventCategory(str, Enum):
    """No documentation"""
    PROCEDURE = 'PROCEDURE'
    MEASUREMENT = 'MEASUREMENT'
    OCCURRENCE = 'OCCURRENCE'
    __str__ = str.__str__

class FeatureCardinality(str, Enum):
    """How many places may be one entity's feature: ONE (a start, a soma) or MANY (widths, puncta)"""
    ONE = 'ONE'
    MANY = 'MANY'
    __str__ = str.__str__

class FileLinkContainerKind(str, Enum):
    """Which sort of container a file link names: the discriminator of `ExportOfInput`. Only the four containers that hold data a file can be written from or read into -- a lens is a selection over a dataset rather than a thing with its own bytes, and a coordinate system is a space, which no file encodes"""
    DATASET = 'DATASET'
    'An array dataset -- the container an image file is converted into, and the one an OME-TIFF is written from.'
    TABLE_DATASET = 'TABLE_DATASET'
    'A table dataset, the container a CSV or parquet file is loaded into.'
    MESH_COLLECTION = 'MESH_COLLECTION'
    'A mesh collection, the container an STL or OBJ file is loaded into.'
    ANNOTATION_COLLECTION = 'ANNOTATION_COLLECTION'
    'An annotation collection, the container a GeoJSON or ROI file is loaded into.'
    __str__ = str.__str__

class FilterKind(str, Enum):
    """No documentation"""
    DICHROIC = 'DICHROIC'
    LONG_PASS = 'LONG_PASS'
    SHORT_PASS = 'SHORT_PASS'
    BAND_PASS = 'BAND_PASS'
    MULTI_PASS = 'MULTI_PASS'
    NEUTRAL_DENSITY = 'NEUTRAL_DENSITY'
    TUNEABLE = 'TUNEABLE'
    OTHER = 'OTHER'
    __str__ = str.__str__

class FrameRelation(str, Enum):
    """Who is in the frames an edge joins, by their owners: a specimen at a time, a setup, an atlas. Stored on the edge, set from its two ends' owners when either changes. Orthogonal to `invariance`: a rigid edge can join two patients, an affine one stay within one"""
    WITHIN = 'WITHIN'
    'The same owner on both sides: one specimen (its sessions, its parts, data derived from it), one setup, one atlas. A derivation always is'
    MOUNTING = 'MOUNTING'
    "A specimen and a setup's frame: where it sat on the instrument"
    NORMALIZING = 'NORMALIZING'
    'Anything into an atlas: comparable across specimens, no longer its own measurement'
    CROSSWALK = 'CROSSWALK'
    'Two frames that hold no one in particular: atlas to atlas, setup to setup'
    ACROSS = 'ACROSS'
    'Two specimens directly, neither part of the other: no atlas between them'
    UNKNOWN = 'UNKNOWN'
    'A registration with a frame no one owns yet (data converted without its specimen): binding the frame settles it'
    __str__ = str.__str__

class GraphTarget(str, Enum):
    """Which of a network's two row sets a GRAPH colouring or rule addresses. A network is the one layer kind with two -- every other source has exactly one set of objects -- and an edge has no durable identity of its own (simplification re-links edges between levels), so an edge's value is *derived*: it takes its start node's value, the same convention the renderer already uses for an edge's object ordinal"""
    NODE = 'NODE'
    "Every node, and the segments and glyphs that touch it: a segment takes its start node's value, so colouring nodes colours the wireframe too."
    EDGE = 'EDGE'
    "Segments only, each taking its start node's value; node glyphs keep the layer's base colour. The honest per-edge statement, since an edge owns no value of its own."
    __str__ = str.__str__

class GridLayerKind(str, Enum):
    """The kind of a grid layer, which says what it reads. HEATMAP reads an array or a sparse matrix whose free axes are the grid's: one cell per position, its value the colour -- genes against cells. CELLS reads a table whose frame is the grid's axes: one cell per row, coloured by the value of a column -- the mean of each cell in each channel of a long-form table, or a value per well of a plate."""
    HEATMAP = 'HEATMAP'
    CELLS = 'CELLS'
    __str__ = str.__str__

class HeldRelation(str, Enum):
    """How a held setting stands to a read. AROUND: It was held while the read ran. TOGETHER: It ran at the same time. PARALLEL: It ran alongside, on its own clock, and nobody said whether at that moment. BEFORE, AFTER: Its turn came earlier, or later. UNKNOWN: Both belong together, but nobody said how"""
    AROUND = 'AROUND'
    TOGETHER = 'TOGETHER'
    PARALLEL = 'PARALLEL'
    BEFORE = 'BEFORE'
    AFTER = 'AFTER'
    UNKNOWN = 'UNKNOWN'
    __str__ = str.__str__

class HoldRole(str, Enum):
    """What something was held for, as light has a role. A light source's. EXCITATION: Makes the sample emit; an MR scanner's, tips the magnetization into view. DEPLETION: Switches emission off again around the spot, as in STED. ACTIVATION: Switches fluorophores on to be excited: PALM, RESOLFT. MANIPULATION: Changes the sample instead of imaging it: bleaching, uncaging, optogenetics, ablation. ILLUMINATION: Is imaged itself. REFERENCE: Interferes with the light from the sample. FOCUS: Finds or holds the focus. An MR scanner's coil or gradients. REFOCUSING: Brings the spins back together for a spin echo. INVERSION, SATURATION_RECOVERY, T2_PREPARATION: Prepares the contrast before the excitation. FAT_SUPPRESSION, WATER_SUPPRESSION, SPATIAL_SATURATION: Takes a signal away. MAGNETIZATION_TRANSFER, TAGGING, LABELLING: Marks tissue, or blood. BLOOD_SUPPRESSION: Takes the signal of flowing blood away. DIFFUSION: Weights the signal by how far water moved. FLOW_ENCODING: Makes the phase tell how fast something moved. SPOILING: Destroys what magnetization was left over"""
    EXCITATION = 'EXCITATION'
    DEPLETION = 'DEPLETION'
    ACTIVATION = 'ACTIVATION'
    MANIPULATION = 'MANIPULATION'
    ILLUMINATION = 'ILLUMINATION'
    REFERENCE = 'REFERENCE'
    FOCUS = 'FOCUS'
    REFOCUSING = 'REFOCUSING'
    INVERSION = 'INVERSION'
    SATURATION_RECOVERY = 'SATURATION_RECOVERY'
    T2_PREPARATION = 'T2_PREPARATION'
    FAT_SUPPRESSION = 'FAT_SUPPRESSION'
    WATER_SUPPRESSION = 'WATER_SUPPRESSION'
    MAGNETIZATION_TRANSFER = 'MAGNETIZATION_TRANSFER'
    SPATIAL_SATURATION = 'SPATIAL_SATURATION'
    TAGGING = 'TAGGING'
    LABELLING = 'LABELLING'
    BLOOD_SUPPRESSION = 'BLOOD_SUPPRESSION'
    DIFFUSION = 'DIFFUSION'
    FLOW_ENCODING = 'FLOW_ENCODING'
    SPOILING = 'SPOILING'
    __str__ = str.__str__

class HopCardinality(str, Enum):
    """How a hop's key values are bound. ONE: the worker holds a scalar per key -- the hover shape -- and binds it as one. MANY: it holds a set (every position a SPARSE step returned) and binds a list, and the lookup returns the key columns with each row so a row says which value it answers. A floor, not a guarantee: a ONE lookup can still return several rows, and a client that collected several parents may execute a ONE step as MANY"""
    ONE = 'ONE'
    "The bound value is a scalar: one id from the sample, or one row's column from the parent hop."
    MANY = 'MANY'
    'The bound value is a set: every position a SPARSE parent returned, or every row a MANY parent did. Bind a list; the keys come back per row.'
    __str__ = str.__str__

class IdentificationKind(str, Enum):
    """How one axis is identified -- the discriminator of `IdentificationInput`, and the same question whether the axis belongs to a sparse matrix or to a table. An axis of positions means nothing until something says what those positions *are*, and there are exactly these five ways to answer. Three of them author a FIELD edge, which is also what makes the data reachable from a layer over that source; `TABLE` and `NETWORK_COLLECTION_NODES` author none -- a table states a foreign key, and a node axis states which collection's nodes it enumerates, scoped by the sibling axis that collection's objects key"""
    DATASET = 'DATASET'
    'A label mask, through its intrinsic pixel grid: its pixel values are the positions along this axis. Authors a FIELD edge, so it is also what makes the data reachable from a layer over that mask.'
    MESH_COLLECTION = 'MESH_COLLECTION'
    'A mesh collection, through its vertex coordinate system: the ids ride on the geometry rows, so a client that picked a surface is already holding one. Authors a FIELD edge, exactly as DATASET does.'
    NETWORK_COLLECTION = 'NETWORK_COLLECTION'
    'A network collection, through its coordinate system, identified by its **object** ids -- one row per traced object (a filament, an arbor, a vessel tree), never per node. The object ids ride on the geometry rows and the object catalog, so a client that picked a wireframe is already holding one. Authors a FIELD edge, exactly as MESH_COLLECTION does. A per-node identification is the sibling member NETWORK_COLLECTION_NODES: a node id is unique only within its object, so it cannot key a row on its own.'
    NETWORK_COLLECTION_NODES = 'NETWORK_COLLECTION_NODES'
    "A network collection's **node** ids -- the values along this axis are node ids, scoped by a sibling INDEX axis keyed by the same collection's object ids (a node id is unique only within its traced object, so the pair is the row's key). Authors no edge, like TABLE, and for the same reason: the object axis' edge already supplies the one id an edge supplies, and this says what the *other* axis enumerates. One such axis makes the table per-node; two over one collection make it per-edge, (source, target) in axis declaration order. Node ids survive every octree level; edge rows resolve exactly at level 0 and on pruned levels and are void on simplified ones, where edges are re-linked chords."
    ANNOTATION_COLLECTION = 'ANNOTATION_COLLECTION'
    'An annotation collection, through its drawing space: a position is the `index` of the shape containing it. Only shapes with an area (polygons, boxes, circles, ...) contain anything. Authors a FIELD edge, exactly as MESH_COLLECTION does.'
    TABLE = 'TABLE'
    "A table whose rows this axis' positions are -- the relation `Column.references` carries, said of the axis. Authors no edge and touches no coordinate system: a table is already in record-land, where the relation is a foreign key rather than a map between spaces. It is what lets a FIELD edge land beside it, because an axis identified this way is one the edge is not expected to supply. Valid on an INDEX axis only: a SPACE or TIME coordinate's values are positions, and a position in nanometres and a row id are different things."
    __str__ = str.__str__

class ImportOutcome(str, Enum):
    """What an import did with one node of a bundle"""
    CREATED = 'CREATED'
    HELD = 'HELD'
    STUB = 'STUB'
    SKIPPED = 'SKIPPED'
    __str__ = str.__str__

class ImportState(str, Enum):
    """What an import would do with one node of a bundle"""
    HELD = 'HELD'
    NEW = 'NEW'
    STUB = 'STUB'
    __str__ = str.__str__

class InstanceVerb(str, Enum):
    """What an instance mention says about its entity: MEASURES (acquired data of a SPECIMEN, in a measurement), MARKS (where a thing is)"""
    MEASURES = 'MEASURES'
    MARKS = 'MARKS'
    __str__ = str.__str__

class InstrumentEdgeKind(str, Enum):
    """What goes from one part to another. LIGHT: Visible or not, as far as optics shape it. ELECTRON: A beam of electrons. XRAY: X-rays. ION: A beam of ions. RADIO: Radio waves, between a coil and the spins. FIELD: A magnetic field. WIRE: An electric signal: what an electrode picked up, or a trigger"""
    LIGHT = 'LIGHT'
    ELECTRON = 'ELECTRON'
    XRAY = 'XRAY'
    ION = 'ION'
    RADIO = 'RADIO'
    FIELD = 'FIELD'
    WIRE = 'WIRE'
    __str__ = str.__str__

class InstrumentElementKind(str, Enum):
    """What a part of an instrument is. One list for every machine, as one instrument can be several: a microscope inside an MR scanner"""
    LASER = 'LASER'
    LAMP = 'LAMP'
    LENS = 'LENS'
    OBJECTIVE = 'OBJECTIVE'
    MIRROR = 'MIRROR'
    BEAM_SPLITTER = 'BEAM_SPLITTER'
    FILTER = 'FILTER'
    SCANNER = 'SCANNER'
    PINHOLE = 'PINHOLE'
    APERTURE = 'APERTURE'
    POLARIZER = 'POLARIZER'
    WAVEPLATE = 'WAVEPLATE'
    PHASE_PLATE = 'PHASE_PLATE'
    MODULATOR = 'MODULATOR'
    DISPERSER = 'DISPERSER'
    DETECTOR = 'DETECTOR'
    CAMERA = 'CAMERA'
    CHANGER = 'CHANGER'
    ELECTRON_SOURCE = 'ELECTRON_SOURCE'
    ELECTRON_LENS = 'ELECTRON_LENS'
    CORRECTOR = 'CORRECTOR'
    MONOCHROMATOR = 'MONOCHROMATOR'
    ENERGY_FILTER = 'ENERGY_FILTER'
    ION_COLUMN = 'ION_COLUMN'
    XRAY_TUBE = 'XRAY_TUBE'
    MAGNET = 'MAGNET'
    GRADIENT = 'GRADIENT'
    COIL = 'COIL'
    SHIM = 'SHIM'
    ELECTRODE = 'ELECTRODE'
    HEADSTAGE = 'HEADSTAGE'
    AMPLIFIER = 'AMPLIFIER'
    STIMULATOR = 'STIMULATOR'
    DIGITIZER = 'DIGITIZER'
    SAMPLE = 'SAMPLE'
    STAGE = 'STAGE'
    BATH = 'BATH'
    GANTRY = 'GANTRY'
    CONSOLE = 'CONSOLE'
    CUSTOM = 'CUSTOM'
    __str__ = str.__str__

class InstrumentModality(str, Enum):
    """What an instrument images or records with: OPTICAL is a light path (optikit states name it), MR, CT, EM and RIG are component graphs (mr, ct, em and rig states name them). One that datasets are `recordedWith` is any of them by its parts, and OTHER when it is several at once, as a microscope in a scanner, or none"""
    OPTICAL = 'OPTICAL'
    MR = 'MR'
    CT = 'CT'
    EM = 'EM'
    RIG = 'RIG'
    OTHER = 'OTHER'
    __str__ = str.__str__

class KindCategory(str, Enum):
    """What a kind's entities are: SPECIMEN (measured), STRUCTURE (found in a specimen), REAGENT (applied to one)"""
    SPECIMEN = 'SPECIMEN'
    STRUCTURE = 'STRUCTURE'
    REAGENT = 'REAGENT'
    __str__ = str.__str__

class KindSource(str, Enum):
    """A public database a kind can name its entry in: PUBCHEM (compounds), UNIPROT (proteins), FPBASE (fluorescent proteins, dyes), ANTIBODY_REGISTRY (antibodies, RRIDs)"""
    PUBCHEM = 'PUBCHEM'
    UNIPROT = 'UNIPROT'
    FPBASE = 'FPBASE'
    ANTIBODY_REGISTRY = 'ANTIBODY_REGISTRY'
    __str__ = str.__str__

class KnownBy(str, Enum):
    """How a value is known. SET: What the instrument was told to do. MEASURED: What a sensor read. INFERRED: Worked out from other values that were stated; it has a `reason`. ASSUMED: Taken from elsewhere, a data sheet or what such instruments do; it has a `reason`"""
    SET = 'SET'
    MEASURED = 'MEASURED'
    INFERRED = 'INFERRED'
    ASSUMED = 'ASSUMED'
    __str__ = str.__str__

class LayerKind(str, Enum):
    """The kind of a layer, discriminating which data source it renders and which rendering settings apply."""
    IMAGE = 'IMAGE'
    "The general image layer: array (lens) data rendered through a composable render graph. The kind for a layer that actually composites -- several channels blended together, a hand-authored transfer curve, an inverted mapping, per-channel opacity. When the recipe's shape is fixed, one of INTENSITY, RGB or PHASOR says so directly and carries its settings as fields."
    INTENSITY = 'INTENSITY'
    'One channel of a lens through one colormap -- or one solid tint -- with contrast limits and gamma, optionally projected over z. The fluorescence workhorse. Its settings are fields rather than a render graph because there is nothing here to composite: the graph form of this was a blend node with a single child, and additively blending one thing is that thing.'
    RGB = 'RGB'
    'Three channels of a lens as the red, green and blue components of one picture -- a photograph, a brightfield slide -- sharing one pair of contrast limits. Its own kind rather than a three-child blend because the two are indistinguishable as graphs, and a three-marker fluorescence acquisition coloured red/green/blue is by far the commoner reading of that shape. Never inferred from that shape, for the same reason: a bootstrapped scene reaches this kind only on something ingest recorded -- channels *named* red, green and blue, or arrays read out of a PNG -- or on a caller saying so. Keeping the three together is the point: they are components of one picture, not three signals to hide and reorder separately.'
    PHASOR = 'PHASOR'
    "One axis of a lens -- MICROTIME or SPECTRUM -- reduced per pixel to a phasor and coloured by it: a lifetime, or a spectral centre of mass. Its recipe lives in `phasorRender`, as a label layer's lives in `labelRender`, because a phasor's transfer maps a (g, s) pair plus a photon count rather than a sampled scalar. A phasor may still appear as a node inside an IMAGE layer's graph, which is what composites one with an ordinary channel."
    LABEL = 'LABEL'
    "A label layer rendering array (lens) data whose values are discrete object ids -- a segmentation or instance map. It shares the image layer's source but none of its render settings: contrast limits, gamma, colormaps and intensity projections are all meaningless over ids, and what it carries instead is an id-to-color hashing, a transparent background id, contour-or-fill, a selection, and an optional `colorBy` dereferencing the FIELD edge that keys the mask's pixels to a table of objects."
    ANNOTATION = 'ANNOTATION'
    'An annotation layer rendering the drawn vector geometry (polygons, boxes, ellipses, lines, paths) of an annotation collection.'
    POINT = 'POINT'
    'A point layer rendering a point cloud (e.g. SMLM localisations, centroids) from columns of a table.'
    TRACK = 'TRACK'
    'A track layer rendering trajectories from columns of a table, grouped by a track id.'
    MESH = 'MESH'
    'A mesh layer rendering a 3D surface reconstruction.'
    NETWORK = 'NETWORK'
    'A network layer rendering a node/edge graph from a konnektion collection -- a traced arbor, a vessel tree, a connectome. Distinct from TRACK, which draws trajectories from a table and can only express a path: a network is a graph, so it carries branch points, and a dividing cell or a dendrite is not a trajectory. Its segments are drawn as camera-facing quads, which is also why `lineWidth` and `nodeSizeColumn` mean something only from SIMILARITY up.'
    VECTOR = 'VECTOR'
    "A vector layer rendering a vector-valued lens -- an optical flow, a deformation field, an orientation map -- as glyphs sampled from the grid. The sixth lens-backed kind, and the value axis is what makes it one: the lens carries a DISPLACEMENT axis whose positions are the components of a per-point offset, so the axis is read as geometry rather than composited as channels. Which axis that is is derived from the axis types (`vectorAxis`), never stored; what the layer carries is view state -- a glyph style, a sampling stride, a magnitude scale and a magnitude colormap window. `glyphScale` maps a magnitude in the component axis's unit to a drawn length in scene units, so like `pointSize` it means something only from SIMILARITY up."
    FIXTURE = 'FIXTURE'
    "A layer rendering a fixture -- a glTF scene of hardware around the sample: a coverslip, a dish, a holder, an objective housing. Not data: the model's own materials are drawn as authored, optionally overridden by one `materialColor` or shown as a `wireframe`. Its vertices are in the model's own unit-carrying space, so a registration into the world converts millimetres into micrometres by the axes' units rather than by a stated factor."
    __str__ = str.__str__

class LayerKindChoices(str, Enum):
    """No documentation"""
    IMAGE = 'IMAGE'
    INTENSITY = 'INTENSITY'
    RGB = 'RGB'
    PHASOR = 'PHASOR'
    LABEL = 'LABEL'
    ANNOTATION = 'ANNOTATION'
    POINT = 'POINT'
    TRACK = 'TRACK'
    MESH = 'MESH'
    NETWORK = 'NETWORK'
    VECTOR = 'VECTOR'
    FIXTURE = 'FIXTURE'
    __str__ = str.__str__

class LensKind(str, Enum):
    """What a lens selects over: an array (by index slices, re-indexing into a space of its own), or a table, a sparse dataset, a mesh collection, a network collection, an annotation collection or a fixture (by value windows, in the container's own space)."""
    ARRAY = 'ARRAY'
    TABLE = 'TABLE'
    SPARSE = 'SPARSE'
    MESH = 'MESH'
    NETWORK = 'NETWORK'
    ANNOTATION = 'ANNOTATION'
    FIXTURE = 'FIXTURE'
    __str__ = str.__str__

class LightRole(str, Enum):
    """What light is for. EXCITATION: Makes the sample emit; both beams of CARS or SRS. DEPLETION: Switches emission off again around the spot, as in STED. ACTIVATION: Switches fluorophores on to be excited: PALM, RESOLFT. MANIPULATION: Changes the sample instead of imaging it: bleaching, uncaging, optogenetics, ablation. EMISSION: Comes from the sample, at a wavelength of its own. SCATTER: Was sent another way by the sample: dark field, iSCAT, Brillouin. ILLUMINATION: Is imaged itself, transmitted or reflected. REFERENCE: Interferes with the light from the sample: OCT, holography, iSCAT. FOCUS: Finds or holds the focus and is not in the image"""
    EXCITATION = 'EXCITATION'
    DEPLETION = 'DEPLETION'
    ACTIVATION = 'ACTIVATION'
    MANIPULATION = 'MANIPULATION'
    EMISSION = 'EMISSION'
    SCATTER = 'SCATTER'
    ILLUMINATION = 'ILLUMINATION'
    REFERENCE = 'REFERENCE'
    FOCUS = 'FOCUS'
    __str__ = str.__str__

class LineageEdgeKind(str, Enum):
    """What a lineage edge records: a derivation (between containers, or from a shape to data computed along or within it), an ingest, an export, a shape made from a shape, or shapes a person judged on data (only where `judgedShapes` asks)"""
    DERIVATION = 'DERIVATION'
    INGEST = 'INGEST'
    EXPORT = 'EXPORT'
    SHAPE_DERIVATION = 'SHAPE_DERIVATION'
    JUDGED_ON = 'JUDGED_ON'
    __str__ = str.__str__

class LineageNodeKind(str, Enum):
    """What a lineage node is: one of the containers, a file, or a shape (a thing or a kind only in a delete's preflight). A shape is reached only by walking from one -- rooted at it, or from a shape made from it -- never fanned out to from its collection"""
    DATASET = 'DATASET'
    TABLE_DATASET = 'TABLE_DATASET'
    SPARSE_DATASET = 'SPARSE_DATASET'
    SCALAR_DATASET = 'SCALAR_DATASET'
    MESH_COLLECTION = 'MESH_COLLECTION'
    NETWORK_COLLECTION = 'NETWORK_COLLECTION'
    ANNOTATION_COLLECTION = 'ANNOTATION_COLLECTION'
    FIXTURE = 'FIXTURE'
    FILE = 'FILE'
    ANNOTATION = 'ANNOTATION'
    ENTITY = 'ENTITY'
    ENTITY_KIND = 'ENTITY_KIND'
    LEVEL = 'LEVEL'
    ANCHOR = 'ANCHOR'
    INSTRUMENT = 'INSTRUMENT'
    RECORDING = 'RECORDING'
    __str__ = str.__str__

class MeshShading(str, Enum):
    """How a mesh surface is lit. Vocabulary a mesh needs and an image has no use for: a raster has no normals to shade with, which is why this sits on the mesh layer rather than anywhere near a render graph."""
    FLAT = 'FLAT'
    'One normal per face, so every facet reads as a facet. Honest about a decimated surface: it shows the triangles the geometry actually has rather than smoothing them away.'
    SMOOTH = 'SMOOTH'
    'Interpolated vertex normals, so the surface reads as curved. The default, and the one that flatters an isosurface.'
    PBR = 'PBR'
    "A metallic-roughness material lit by the viewer's environment. Costs more and looks like a rendering rather than a measurement -- reach for it for a figure, not for reading data."
    MATCAP = 'MATCAP'
    'A pre-lit sphere texture sampled in view space. Lighting does not move with the camera, which makes shape easy to read and comparisons between two views fair.'
    UNLIT = 'UNLIT'
    'No lighting at all: every fragment takes the material colour or the colour-by value. The right choice when the colour *is* the measurement and shading would be read as one.'
    __str__ = str.__str__

class MrAcquisitionKind(str, Enum):
    """Whether the data was encoded slice by slice (TWO_D) or as a volume (THREE_D)"""
    TWO_D = 'TWO_D'
    THREE_D = 'THREE_D'
    __str__ = str.__str__

class MrCoilType(str, Enum):
    """How a coil is built, as DICOM's Receive (0018,9043) and Transmit Coil Type (0018,9051) name it"""
    BODY = 'BODY'
    VOLUME = 'VOLUME'
    SURFACE = 'SURFACE'
    MULTICOIL = 'MULTICOIL'
    EXTREMITY = 'EXTREMITY'
    __str__ = str.__str__

class MrComponentKind(str, Enum):
    """What a part of an MR scanner is"""
    SCANNER = 'SCANNER'
    MAGNET = 'MAGNET'
    GRADIENT = 'GRADIENT'
    COIL = 'COIL'
    CUSTOM = 'CUSTOM'
    __str__ = str.__str__

class MrNucleus(str, Enum):
    """The nucleus imaged, as DICOM (0018,9100) names it"""
    H1 = 'H1'
    H2 = 'H2'
    HE3 = 'HE3'
    LI7 = 'LI7'
    C13 = 'C13'
    O17 = 'O17'
    F19 = 'F19'
    NA23 = 'NA23'
    P31 = 'P31'
    XE129 = 'XE129'
    __str__ = str.__str__

class MrPreparation(str, Enum):
    """How the magnetization was prepared before the excitation, as DICOM's MR Pulse Sequence and MR Modifier modules tell them apart"""
    INVERSION = 'INVERSION'
    SATURATION_RECOVERY = 'SATURATION_RECOVERY'
    T2_PREPARATION = 'T2_PREPARATION'
    FAT_SUPPRESSION = 'FAT_SUPPRESSION'
    WATER_SUPPRESSION = 'WATER_SUPPRESSION'
    MAGNETIZATION_TRANSFER = 'MAGNETIZATION_TRANSFER'
    SPATIAL_SATURATION = 'SPATIAL_SATURATION'
    TAGGING = 'TAGGING'
    LABELLING = 'LABELLING'
    __str__ = str.__str__

class MrScanningSequence(str, Enum):
    """The MR sequence family, as DICOM (0018,0020) and BIDS `ScanningSequence` name it"""
    SPIN_ECHO = 'SPIN_ECHO'
    INVERSION_RECOVERY = 'INVERSION_RECOVERY'
    GRADIENT_RECALLED = 'GRADIENT_RECALLED'
    ECHO_PLANAR = 'ECHO_PLANAR'
    RESEARCH = 'RESEARCH'
    __str__ = str.__str__

class MrSpoiling(str, Enum):
    """How left-over transverse magnetization was destroyed, as DICOM (0018,9016) names it"""
    RF = 'RF'
    GRADIENT = 'GRADIENT'
    RF_AND_GRADIENT = 'RF_AND_GRADIENT'
    __str__ = str.__str__

class MrSteadyState(str, Enum):
    """Which magnetization a rapid sequence held in a steady state, as DICOM (0018,9017) names it"""
    FREE_PRECESSION = 'FREE_PRECESSION'
    TRANSVERSE = 'TRANSVERSE'
    TIME_REVERSED = 'TIME_REVERSED'
    LONGITUDINAL = 'LONGITUDINAL'
    __str__ = str.__str__

class MrStepKind(str, Enum):
    """What a step of the pulse train does to the spins"""
    PREPARE = 'PREPARE'
    EXCITE = 'EXCITE'
    REFOCUS = 'REFOCUS'
    DIFFUSE = 'DIFFUSE'
    READ = 'READ'
    SPOIL = 'SPOIL'
    __str__ = str.__str__

class MrTrajectory(str, Enum):
    """The path the readout took through k-space, as DICOM (0018,9032) names it"""
    RECTILINEAR = 'RECTILINEAR'
    RADIAL = 'RADIAL'
    SPIRAL = 'SPIRAL'
    __str__ = str.__str__

class ObjectiveImmersion(str, Enum):
    """No documentation"""
    OIL = 'OIL'
    WATER = 'WATER'
    WATER_DIPPING = 'WATER_DIPPING'
    AIR = 'AIR'
    MULTI = 'MULTI'
    GLYCEROL = 'GLYCEROL'
    OTHER = 'OTHER'
    __str__ = str.__str__

class Origin(str, Enum):
    """Who made data from its sources: COMPUTED by a function (rerun it to check), or JUDGED by a person looking at them (a statement, not reproducible). One per object: its edges or sources all say the same"""
    COMPUTED = 'COMPUTED'
    JUDGED = 'JUDGED'
    __str__ = str.__str__

class ParameterType(str, Enum):
    """The type of a parameter's or attribute's value: CHOICE is one of its `choices`, DATE an ISO date, PEAKS `{excitation?, emission}` and STAIN `{absorbance?, vector?}` in nm"""
    FLOAT = 'FLOAT'
    INT = 'INT'
    STRING = 'STRING'
    BOOL = 'BOOL'
    CHOICE = 'CHOICE'
    DATE = 'DATE'
    KINDS = 'KINDS'
    PEAKS = 'PEAKS'
    STAIN = 'STAIN'
    __str__ = str.__str__

class PartKind(str, Enum):
    """The kind of one part of a BY_DIMENSION: how it maps its own input axes onto its own output axes."""
    IDENTITY = 'IDENTITY'
    'The same positions, said twice: each input axis onto the output axis in the same place, converted between their units.'
    SCALE = 'SCALE'
    'A per-axis multiplication. Takes `scale`, one entry per input axis of the part.'
    TRANSLATION = 'TRANSLATION'
    'A per-axis offset. Takes `translation`, one entry per input axis of the part.'
    AFFINE = 'AFFINE'
    'A general affine map. Takes `affine`, one row per output axis of the part and one column per input axis plus the offset.'
    ROTATION = 'ROTATION'
    'A rotation. Takes `affine`: the orthonormal matrix, in the layout an AFFINE uses.'
    FIELD = 'FIELD'
    "A map given by the values of an array rather than by a formula. Takes `field`: the array's coordinate system (a node of this graph), and the unit and declared range of its values. Whether the values are absolute POSITIONS or per-point OFFSETS is read from the array's value axis -- COORDINATE or DISPLACEMENT -- and a scalar array gives one axis: a time, or an id. Values landing on an INDEX axis are ids, so the part is a key -- a label mask, whose own pixels are the map -- and places nothing. Not invertible in closed form, so a path never walks it backwards."
    CONSTANT = 'CONSTANT'
    "Every point of the input onto one position of the output's INDEX axes: a coarse key (a stack within atlas structure 382). Takes `constant`, one id per output axis, and no input axes. Places nothing."
    __str__ = str.__str__

class PartScope(str, Enum):
    """How much one identifier names. UNIT: One physical piece, by its serial or device id. PRODUCT: A model anyone can buy, by its article number. SCHEMATIC: A design, with its version"""
    UNIT = 'UNIT'
    PRODUCT = 'PRODUCT'
    SCHEMATIC = 'SCHEMATIC'
    __str__ = str.__str__

class PathElementKind(str, Enum):
    """How an element acts on the light"""
    LASER = 'LASER'
    LAMP = 'LAMP'
    LENS = 'LENS'
    OBJECTIVE = 'OBJECTIVE'
    MIRROR = 'MIRROR'
    BEAM_SPLITTER = 'BEAM_SPLITTER'
    FILTER = 'FILTER'
    SCANNER = 'SCANNER'
    PINHOLE = 'PINHOLE'
    APERTURE = 'APERTURE'
    POLARIZER = 'POLARIZER'
    WAVEPLATE = 'WAVEPLATE'
    PHASE_PLATE = 'PHASE_PLATE'
    MODULATOR = 'MODULATOR'
    DISPERSER = 'DISPERSER'
    DETECTOR = 'DETECTOR'
    CCD = 'CCD'
    SAMPLE = 'SAMPLE'
    STAGE = 'STAGE'
    CHANGER = 'CHANGER'
    CUSTOM = 'CUSTOM'
    __str__ = str.__str__

class PathElementSubkind(str, Enum):
    """What sort of its kind an element is. A MODULATOR's: SLM: A spatial light modulator, which shapes phase or polarization by pixel. DMD: A digital micromirror device, which switches light by pixel. DEFORMABLE_MIRROR: Bends the wavefront, as adaptive optics do. AOM: Acousto-optic: switches, dims or shifts a beam. EOM: Electro-optic: turns phase or polarization fast, a Pockels cell. GRATING: Projects stripes, as in structured illumination"""
    SLM = 'SLM'
    DMD = 'DMD'
    DEFORMABLE_MIRROR = 'DEFORMABLE_MIRROR'
    AOM = 'AOM'
    EOM = 'EOM'
    GRATING = 'GRATING'
    __str__ = str.__str__

class PathVia(str, Enum):
    """How light left an element"""
    TRANSMITTED = 'TRANSMITTED'
    REFLECTED = 'REFLECTED'
    __str__ = str.__str__

class PhasorColorMode(str, Enum):
    """What a phasor render node derives a pixel's color from."""
    PHASE = 'PHASE'
    'The angle of the phasor. Over a microtime axis this is the phase lifetime (tau_phi); over a spectrum axis, the spectral centre of mass.'
    MODULATION = 'MODULATION'
    'The modulus of the phasor. Over a microtime axis this is the modulation lifetime (tau_m); it exceeds tau_phi exactly when the decay is multi-exponential.'
    AVERAGE = 'AVERAGE'
    'The mean of the phase- and modulation-derived values.'
    __str__ = str.__str__

class PhasorCursorKind(str, Enum):
    """The shape of a region selected in phasor space."""
    CIRCLE = 'CIRCLE'
    'A disc, given by its centre (g, s) and a radius.'
    POLYGON = 'POLYGON'
    'An arbitrary closed region, given by at least three (g, s) vertices.'
    __str__ = str.__str__

class PlacementState(str, Enum):
    """Whether a layer has a place in its scene's world, and if not, why not. Derived, never stored."""
    PLACED = 'PLACED'
    "The layer's data reaches the scene's world: `pathToWorld` is the route."
    CONDITIONAL = 'CONDITIONAL'
    "The layer's data is registered, but only at particular coordinates — a per-channel or per-timepoint correction, written as one selector-scoped edge per index. Where it sits genuinely depends on where you are standing, so `pathToWorld` and `asAffine` are null until you pass `at`, and answer for that coordinate when you do. This is a placement, not a gap: there is nothing to author."
    UNREGISTERED = 'UNREGISTERED'
    "Nothing yet relates this layer's data to the scene's world. `pathToWorld` is null because the registration is *missing* — this is a gap in the data, and authoring the edge closes it."
    UNMAPPABLE = 'UNMAPPABLE'
    "This layer's data can never be placed: it reaches the world only across an UNMAPPABLE edge, which declares that no point correspondence exists, and it reaches nowhere else. `pathToWorld` is null because there is nothing to find — badge it, and do not go looking for the missing registration."
    __str__ = str.__str__

class PlacementValidity(str, Enum):
    """How much a transformation edge's map is actually known: guessed, inferred from metadata, authored by someone, or validated against the data. A layer's validity is derived from it, never stored: the weakest edge on its path to world."""
    MANUAL = 'MANUAL'
    'Someone authored this map -- a registration pipeline, a human with a matrix. It exists on purpose, but nothing has checked it against the data.'
    INFERRED = 'INFERRED'
    'The numbers were read from acquisition metadata (a pixel size, a stage pose). As right as the metadata is.'
    VALIDATED = 'VALIDATED'
    'Exact or checked: either the server derived the map from shapes and slices, so it cannot be wrong, or someone validated an authored registration against the data.'
    UNKNOWN = 'UNKNOWN'
    'This map was assumed, never measured -- badge it. The server writes it nowhere: nothing fabricates a placement any more, so an edge wears UNKNOWN only because a client said so on `createTransformation`, or because it is a historical auto-registered edge.'
    __str__ = str.__str__

class PlanStatus(str, Enum):
    """Where a plan stands: PLANNED, DONE (its event recorded), SKIPPED or CANCELLED"""
    PLANNED = 'PLANNED'
    DONE = 'DONE'
    SKIPPED = 'SKIPPED'
    CANCELLED = 'CANCELLED'
    __str__ = str.__str__

class PortRole(str, Enum):
    """No documentation"""
    INPUT = 'INPUT'
    OUTPUT = 'OUTPUT'
    __str__ = str.__str__

class PreferredView(str, Enum):
    """How a viewer should open a scene: flat, volumetric, or its own choice."""
    TWO_D = 'TWO_D'
    'Open flat: the cross-section view, one slice at a time.'
    THREE_D = 'THREE_D'
    'Open volumetric: the projection view, looking at the data as a body.'
    QUAD = 'QUAD'
    'Open in four linked panels: the three orthogonal cross-sections (XY, XZ, YZ) beside the projection view, one cursor through all of them.'
    AUTO = 'AUTO'
    'No preference stated -- the viewer decides, e.g. from whether the data has a z axis with depth. The default: a scene nobody has expressed a preference for should not claim one.'
    __str__ = str.__str__

class ProjectionMode(str, Enum):
    """The 3D projection / rendering mode applied to a volumetric (z-stacked) render, whether that is an IMAGE layer's projection node or an INTENSITY layer's `projectionMode`."""
    MIP = 'MIP'
    'Maximum intensity projection: each output pixel takes the maximum value along the z-axis.'
    ATTENUATED_MIP = 'ATTENUATED_MIP'
    'Attenuated maximum intensity projection, weighting samples by depth so nearer samples dominate.'
    VOLUME = 'VOLUME'
    'Alpha volume rendering: samples along z are alpha-composited front-to-back.'
    ISOSURFACE = 'ISOSURFACE'
    'Isosurface rendering: a surface is extracted at a threshold value.'
    __str__ = str.__str__

class PulseKind(str, Enum):
    """No documentation"""
    CW = 'CW'
    SINGLE = 'SINGLE'
    QSWITCHED = 'QSWITCHED'
    REPETITIVE = 'REPETITIVE'
    MODE_LOCKED = 'MODE_LOCKED'
    OTHER = 'OTHER'
    __str__ = str.__str__

class ReadoutAggregate(str, Enum):
    """How a readout makes one value of the many it may find"""
    MEAN = 'MEAN'
    MEDIAN = 'MEDIAN'
    MIN = 'MIN'
    MAX = 'MAX'
    SUM = 'SUM'
    COUNT = 'COUNT'
    LATEST = 'LATEST'
    ONLY = 'ONLY'
    __str__ = str.__str__

class ReadoutPick(str, Enum):
    """Which table a readout's row path reads when it ends at several: ONLY warns and reads none, FIRST the oldest, LATEST the newest"""
    ONLY = 'ONLY'
    FIRST = 'FIRST'
    LATEST = 'LATEST'
    __str__ = str.__str__

class ReadoutSource(str, Enum):
    """Where a readout's values come from"""
    SCALAR = 'SCALAR'
    ATTRIBUTE = 'ATTRIBUTE'
    MARKS = 'MARKS'
    TABLE = 'TABLE'
    __str__ = str.__str__

class ReadoutWithin(str, Enum):
    """Whose a readout measure reads: SELF, the row's own feature; INSIDE, the places inside the data it is of (an AIS marked on an image of the sample), by their kind and feature"""
    SELF = 'SELF'
    INSIDE = 'INSIDE'
    __str__ = str.__str__

class ReconstructedBy(str, Enum):
    """How axes of a dataset were calculated from what was read. FOURIER: From frequencies: the lines of an MR scan, the stripes of a SIM, the spectrum of an OCT. PROJECTION: From views through the sample: a CT, a tilt series, a rotating sample. DIFFERENCE: By subtracting reads: flow, or a label. UNMIXING: By telling apart what each read had of several things: fluorophores, or water and fat. REASSIGNMENT: By moving what each detector element saw to where it came from, as in an Airyscan. LOCALIZATION: From the positions of single emitters"""
    FOURIER = 'FOURIER'
    PROJECTION = 'PROJECTION'
    DIFFERENCE = 'DIFFERENCE'
    UNMIXING = 'UNMIXING'
    REASSIGNMENT = 'REASSIGNMENT'
    LOCALIZATION = 'LOCALIZATION'
    __str__ = str.__str__

class RoleDirection(str, Enum):
    """How a role takes part: IN (taken in: the antibody, the fixative, the brains pooled, the egg; a helper when nothing is made from it), THROUGH (the subject, which carries on: the mouse injected, the slice stained, the patient operated on), OUT (made by the event: the slices cut, the pups)"""
    IN = 'IN'
    THROUGH = 'THROUGH'
    OUT = 'OUT'
    __str__ = str.__str__

class RuleMode(str, Enum):
    """Whether a curator's declaration suggests or rules"""
    SUGGESTION = 'SUGGESTION'
    RULE = 'RULE'
    __str__ = str.__str__

class ScalarKeyTier(str, Enum):
    """How near a shape a scalar key was used"""
    SHAPE = 'SHAPE'
    KIND = 'KIND'
    COLLECTION = 'COLLECTION'
    ORGANIZATION = 'ORGANIZATION'
    __str__ = str.__str__

class ScaleMethod(str, Enum):
    """How a pyramid level's voxels were computed from the level above it. Stated, never derived -- nothing about two arrays says whether one was averaged or picked out of the other -- and it matters because over an array of object ids only NEAREST and MODE are allowed: every other method returns numbers that were not in the input, and an invented id is an object that does not exist."""
    NEAREST = 'NEAREST'
    'One source voxel, carried through unchanged. Label-safe: the value was already there.'
    MODE = 'MODE'
    'The most frequent value in the source window. Label-safe, and the better of the two for a mask -- it keeps the object that actually dominates the window rather than whichever one the sampling grid happens to land on.'
    LINEAR = 'LINEAR'
    'Linear interpolation over the source window. Invents intermediate values, so never over ids.'
    CUBIC = 'CUBIC'
    'Cubic interpolation. Invents intermediate values, and overshoots past the input range at edges.'
    AREA = 'AREA'
    'The mean over the source window -- the usual image-pyramid default, and the usual way a mask pyramid gets silently ruined.'
    GAUSSIAN = 'GAUSSIAN'
    'A Gaussian-weighted average over the source window.'
    MAX = 'MAX'
    'The maximum of the source window. Returns a real value, but over ids it biases every boundary toward whichever object sorts higher, so it is not label-safe either.'
    MIN = 'MIN'
    "The minimum of the source window. Not label-safe, for the mirror of MAX's reason."
    __str__ = str.__str__

class SegmentationKind(str, Enum):
    """What the integer values of a segmentation mean, recorded on an anchor"""
    INSTANCE = 'INSTANCE'
    'One id per object: two cells, two ids. 0 is background.'
    SEMANTIC = 'SEMANTIC'
    'One id per class: every nucleus is 1. 0 is background.'
    __str__ = str.__str__

class SourceCompression(str, Enum):
    """What compression had done to a dataset's values before it came here: LOSSLESS (every value as it was measured) or LOSSY (values changed to make it smaller: a phone's JPEG, most slide scans). A statement about where the values come from, never about how they are stored"""
    LOSSLESS = 'LOSSLESS'
    LOSSY = 'LOSSY'
    __str__ = str.__str__

class SparseDatasetSpec(str, Enum):
    """What a sparse matrix structurally is, read off its axes, its shape and the layouts its store holds; a sparse lens answers the same vocabulary over what its windows leave free. Exactly one rank member (SCALAR/VECTOR/MATRIX/TENSOR) ever holds, by how many axes still have more than one position: an axis of a single position does not count, and neither does one a window pins to one position (min == max). SLICE is what the whole amounts to when a picker can read it."""
    SCALAR = 'SCALAR'
    'No axis left free: one value.'
    VECTOR = 'VECTOR'
    "One axis left free: one value per position along it -- one feature across every object, or one object's whole profile."
    MATRIX = 'MATRIX'
    'Two axes left free. What a whole sparse dataset ordinarily is.'
    TENSOR = 'TENSOR'
    'Three or more axes left free.'
    SLICE = 'SLICE'
    'One whole-number position pinned on every axis the matrix identifies itself by and on no other, with a layout that makes the read one contiguous range: one value per object, which is what a SPARSE colour or filter picker entry reads. Never true of a whole dataset.'
    __str__ = str.__str__

class StatedBasis(str, Enum):
    """How the machine came by a stated value"""
    MEASURED = 'MEASURED'
    CALCULATED = 'CALCULATED'
    __str__ = str.__str__

class StatedKind(str, Enum):
    """What a machine stated. PIXEL_SIZE: A detector's pixel, at the sample. PINHOLE_AIRY: A pinhole's diameter, in Airy units"""
    PIXEL_SIZE = 'PIXEL_SIZE'
    PINHOLE_AIRY = 'PINHOLE_AIRY'
    __str__ = str.__str__

class StatedTrust(str, Enum):
    """Whether a stated value wins over the calculated one. OVERRIDE: It wins: a calibration known to be measured. SUGGESTION: Used only where nothing complete can be calculated"""
    OVERRIDE = 'OVERRIDE'
    SUGGESTION = 'SUGGESTION'
    __str__ = str.__str__

class TableDatasetSpec(str, Enum):
    """What a table structurally is, materialized from its declared columns at creation; a table lens answers the same vocabulary over what its windows leave free -- a coordinate column a window pins to one value (min == max) no longer counts, so one frame of a tracking result is not TIMED. Specs stack: a tracking result is POINTS_2D, TIMED and TRACKED at once. Exactly one placement member (RECORDS/POINTS_1D/POINTS_2D/POINTS_3D/POINTS_ND) ever holds; the others are modifiers, one per fact the schema declares, and SERIES for a table that is one value against one measured coordinate. Declared, not measured: where an array's spec counts an axis only when it has more than one position, a table's is read off its schema alone, because the server never scans the rows."""
    RECORDS = 'RECORDS'
    'No SPACE coordinate column: the rows are records rather than positions -- one per object with its measurements. Nothing places them in a scene.'
    POINTS_1D = 'POINTS_1D'
    'One SPACE coordinate column: positions along a line.'
    POINTS_2D = 'POINTS_2D'
    'Two SPACE coordinate columns: points in a plane. The least a point layer draws.'
    POINTS_3D = 'POINTS_3D'
    'Three SPACE coordinate columns: points in a volume.'
    POINTS_ND = 'POINTS_ND'
    'Four or more SPACE coordinate columns.'
    TIMED = 'TIMED'
    'Declares a TIME coordinate column: each row sits at an instant.'
    TRACKED = 'TRACKED'
    'Declares a TRACK_ID column: rows group into trajectories. With POINTS_2D or more, what a track layer draws.'
    HIERARCHICAL = 'HIERARCHICAL'
    "Declares a PARENT column: the rows form a tree over the table's row key."
    BOXED = 'BOXED'
    "Declares BOUND columns: each row's box in the grid of the mask keying the table, so a label can be cropped to."
    GROUPED = 'GROUPED'
    'Declares a GROUP_ID column: rows group into connected objects that are not trajectories -- the nodes of one arbor, the points of one cluster.'
    KEYED = 'KEYED'
    "A column's values identify rows of another table (`Column.references`): a foreign key out of this table, or the table an INDEX coordinate enumerates."
    NODE_TABLE = 'NODE_TABLE'
    'One INDEX coordinate column holds the node ids of a network collection: one row per node.'
    EDGE_TABLE = 'EDGE_TABLE'
    'Two INDEX coordinate columns hold node ids of one network collection: one row per edge, (source, target) in column order.'
    SERIES = 'SERIES'
    "Exactly one measured coordinate column (SPACE or TIME) and at least one numeric ATTRIBUTE column: a value against a position, what a chart draws as a SERIES layer with nothing left to choose but the value. Not the only table a chart can draw -- one with several measured coordinates is drawn along whichever the chart's axis is registered to -- and it says nothing about placement: whether a given chart can draw it depends on what is registered."
    __str__ = str.__str__

class TransformInvariance(str, Enum):
    """Which geometric properties survive a coordinate transformation. A nested hierarchy -- each class preserves strictly less than the one above it -- so the class of a composed path is the weakest of its steps. Derived from a transformation's `kind`, never stored: a column could contradict the parameters, and the parameters would be right."""
    ISOMETRY = 'ISOMETRY'
    'Distances, angles and areas all transfer unchanged: a length measured on one side IS that length on the other. An identity, a translation, a rotation, an axis permutation.'
    SIMILARITY = 'SIMILARITY'
    'Angles and length *ratios* transfer; every absolute length scales by one common factor. A circle is still a circle, just a different size -- so anything dimensionless carries across untouched, and anything measured needs the one factor.'
    AFFINE = 'AFFINE'
    'Parallelism and area *ratios* transfer; angles and distances do not. A square may arrive a parallelogram, so an angle or a length read on one side means nothing on the other. Stated for every AFFINE edge, including one whose matrix happens to be rigid: telling those apart needs an SVD, which is numerics inside a metadata answer -- the same line the graph draws when it declines to catch a singular affine.'
    DIFFEOMORPHIC = 'DIFFEOMORPHIC'
    'Topology at best, and only locally: the Jacobian varies with position, so no distance, angle, area or ratio survives anywhere. A ceiling, not a guarantee -- a FIELD is many-to-one on purpose (an object is a set of pixels), and such a map is not a diffeomorphism at all.'
    NONE = 'NONE'
    'Nothing corresponds. On an edge, an UNMAPPABLE: a declared non-correspondence. On a layer, no path to the world at all -- `placement` says which of the two reasons applies.'
    __str__ = str.__str__

class TransformKind(str, Enum):
    """The kind of a coordinate transformation, discriminating how its parameters are interpreted. Direction is always forward: input -> output."""
    IDENTITY = 'IDENTITY'
    'The identity map. Input and output coordinates are the same.'
    SCALE = 'SCALE'
    'A per-axis multiplication. Its `scale` has one entry per input axis.'
    TRANSLATION = 'TRANSLATION'
    'A per-axis offset. Its `translation` has one entry per input axis.'
    MAP_AXIS = 'MAP_AXIS'
    'A permutation of axes, mapping each input axis to an output axis by name.'
    AFFINE = 'AFFINE'
    'A general affine map, given as an M x (N+1) matrix with rows outermost.'
    ROTATION = 'ROTATION'
    'A rotation, given as an orthonormal matrix.'
    SEQUENCE = 'SEQUENCE'
    'An ordered composition of steps, applied first to last. The steps are carried on the edge itself.'
    BY_DIMENSION = 'BY_DIMENSION'
    'Parts side by side, each mapping its own input axes onto its own output axes by one kind (`PartKind`) -- a pixel size on (y, x), the instants of each frame read from an array on t. An axis no part names is one the edge says nothing about: nothing passes through implicitly.'
    UNMAPPABLE = 'UNMAPPABLE'
    'A declared NON-correspondence: the two systems are related — one was derived from the other — and no point of either maps to a point of the other. It carries no parameters, is constrained by no rank, has no matrix, and is never walked by a placement search, in either direction. Recording an IDENTITY instead would be a lie; recording nothing would lose the lineage.'
    __str__ = str.__str__

class TransformKindChoices(str, Enum):
    """No documentation"""
    IDENTITY = 'IDENTITY'
    SCALE = 'SCALE'
    TRANSLATION = 'TRANSLATION'
    MAP_AXIS = 'MAP_AXIS'
    AFFINE = 'AFFINE'
    ROTATION = 'ROTATION'
    SEQUENCE = 'SEQUENCE'
    BY_DIMENSION = 'BY_DIMENSION'
    UNMAPPABLE = 'UNMAPPABLE'
    __str__ = str.__str__

class ValueQuantity(str, Enum):
    """What the values are of, where they are not simply how much signal there was"""
    MAGNITUDE = 'MAGNITUDE'
    "How long the signal's vector was, whatever way it pointed: an ordinary MR image."
    PHASE = 'PHASE'
    "Which way the signal's vector pointed."
    REAL = 'REAL'
    'The real part of a complex signal.'
    IMAGINARY = 'IMAGINARY'
    'The imaginary part of a complex signal.'
    FIELD_MAP = 'FIELD_MAP'
    'How far the static field was off, as a frequency.'
    VELOCITY = 'VELOCITY'
    'How fast something moved.'
    ATTENUATION = 'ATTENUATION'
    "How much of the X-rays was taken away: a CT's values, in Hounsfield units."
    DISTANCE = 'DISTANCE'
    'How far each point is from something: a distance map. The label says from what.'
    __str__ = str.__str__

class ValueRelation(str, Enum):
    """What a derivation did to the values -- the axis the spatial kind says nothing about. A threshold is spatially IDENTITY with categorized values; a crop is value-identical; a table of per-object intensities is measured. Stated on the derivation edge (one event, one row, two orthogonal statements); the algorithm and its parameters belong to task provenance, not here."""
    IDENTICAL = 'IDENTICAL'
    "The target's numbers are the source's numbers (a crop, an axis reorder): value statistics -- histograms, contrast limits -- transfer across the edge."
    TRANSFORMED = 'TRANSFORMED'
    "The same quantity with new numbers (a deconvolution, a normalization, a denoise): still an intensity, but nothing computed on the source's values transfers."
    CATEGORIZED = 'CATEGORIZED'
    'The values became labels or classes (a threshold, a segmentation): a different value domain. This is the structural signal that lets a bootstrapped scene render the data as a label map.'
    MEASURED = 'MEASURED'
    __str__ = str.__str__

class VolumeRole(str, Enum):
    """What an atlas volume is: TEMPLATE (to register against) or ANNOTATION (structure indices)"""
    TEMPLATE = 'TEMPLATE'
    ANNOTATION = 'ANNOTATION'
    __str__ = str.__str__