from datetime import datetime
from kanne.scalars import GenericQuantity
from mikro.traits import DatasetTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_AddedAxisValue, _fragment_AxisValue, _fragment_Claim, _fragment_ElementConfig, _fragment_KeptPositions, _fragment_LightPath, _fragment_Nominal, _fragment_NominalBasis, _fragment_Part, _fragment_PathPiece, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_RawAxis, _fragment_RecordedBlock, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith, _fragment_Recording, _fragment_StatedSettings
from .enums import BlockKind, BlockOrder, ClaimKind, Combination, HoldRole, KnownBy, ReconstructedBy, SettingsKind
from .recorded_with import RecordedWith

class PlainAxisValueConstantValue(_DeferredModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    reason: str | None = Field(default=None)
    'Why it is known like that: what it was worked out from, or where it was taken from'
    quantity: GenericQuantity | None = Field(default=None)
    'With its unit'
    number: float | None = Field(default=None)
    'A number without a unit'
    text: str | None = Field(default=None)
    'A name'
    flag: bool | None = Field(default=None)
    'Yes or no'

class PlainAxisValueLinearValue(_DeferredModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    reason: str | None = Field(default=None)
    'Why it is known like that: what it was worked out from, or where it was taken from'
    axis: str
    'The axis it runs along'
    start: GenericQuantity
    'At the first position'
    stop: GenericQuantity | None = Field(default=None)
    'At the last position; null when a `step` was stated'
    step: GenericQuantity | None = Field(default=None)
    'From one position to the next; null when a `stop` was stated'

class PlainAxisValueListValue(_DeferredModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    reason: str | None = Field(default=None)
    'Why it is known like that: what it was worked out from, or where it was taken from'
    axes: tuple[str, ...]
    'The axes it lists, the last one running fastest'
    numbers: tuple[float | None, ...] | None = Field(default=None)
    'The numbers'
    unit: str | None = Field(default=None)
    'Their unit'
    texts: tuple[str | None, ...] | None = Field(default=None)
    'Or the names'
    flags: tuple[bool | None, ...] | None = Field(default=None)
    'Or the yeses and noes'

class PlainAxisValuePiecesValue(_DeferredModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)

class PlainAxisValueLookupValue(_DeferredModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    reason: str | None = Field(default=None)
    'Why it is known like that: what it was worked out from, or where it was taken from'
    dataset: ID
    "The array dataset's id"
    axes: tuple[str, ...]
    "That dataset's axes"
    unit: str | None = Field(default=None)
    'The unit of its numbers'
    low: float
    'The lowest number in it'
    high: float
    'The highest number in it'

class PlainAxisValueSumValue(_DeferredModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
PlainAxisValue = PlainAxisValueConstantValue | PlainAxisValueLinearValue | PlainAxisValueListValue | PlainAxisValuePiecesValue | PlainAxisValueLookupValue | PlainAxisValueSumValue
'What a setting was, over the axes'

class KeptPositions(MikroFetchable, _DeferredModel):
    """A slice along a named axis, with optional start, stop and step"""
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_KeptPositions
        name = 'KeptPositions'
        type = 'Slice'

class RawAxis(MikroFetchable, _DeferredModel):
    """An axis of what was read, of which the dataset only has what was calculated from it"""
    typename: Literal['RawAxis'] = Field(alias='__typename', default='RawAxis', exclude=True)
    name: str
    'What it is called, e.g. `ky`'
    size: int | None = Field(default=None)
    'How many were really read. Null: nobody said'
    becomes: tuple[str, ...]
    'The axes of the dataset that came of it'
    by: ReconstructedBy | None = Field(default=None)
    'How they came of it. Null: nobody said'
    center_index: int | None = Field(default=None, alias='centerIndex')
    'Which turn read the middle of the frequencies'
    reversed: bool | None = Field(default=None)
    'Whether it was read against the axis it became'
    oversampling: float | None = Field(default=None)
    'How many times more was read than the dataset shows'
    acceleration: float | None = Field(default=None)
    'Every how many-th was read, the others filled in from several coils'
    reference_lines: int | None = Field(default=None, alias='referenceLines')
    'How many were read in full to know how to fill in the others'
    fraction: float | None = Field(default=None)
    'Which part was read, the rest filled in by symmetry'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_RawAxis
        name = 'RawAxis'
        type = 'RawAxis'

class AddedAxisValueConstantValue(PlainAxisValueConstantValue, _DeferredModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)

class AddedAxisValueLinearValue(PlainAxisValueLinearValue, _DeferredModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)

class AddedAxisValueListValue(PlainAxisValueListValue, _DeferredModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)

class AddedAxisValuePiecesWhere(_DeferredModel):
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    model_config = ConfigDict(frozen=True)

class AddedAxisValuePieces(_DeferredModel):
    """One part of the dataset, and what a setting was there"""
    typename: Literal['Piece'] = Field(alias='__typename', default='Piece', exclude=True)
    where: tuple[AddedAxisValuePiecesWhere, ...]
    'Which part'
    value: PlainAxisValue
    'What it was there, counted through the part'
    model_config = ConfigDict(frozen=True)

class AddedAxisValuePiecesValue(PlainAxisValuePiecesValue, _DeferredModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    reason: str | None = Field(default=None)
    'Why it is known like that: what it was worked out from, or where it was taken from'
    pieces: tuple[AddedAxisValuePieces, ...]
    'The parts'

class AddedAxisValueLookupValue(PlainAxisValueLookupValue, _DeferredModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)

class AddedAxisValueSumValue(PlainAxisValueSumValue, _DeferredModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
AddedAxisValue = AddedAxisValueConstantValue | AddedAxisValueLinearValue | AddedAxisValueListValue | AddedAxisValuePiecesValue | AddedAxisValueLookupValue | AddedAxisValueSumValue
'What a setting was, over the axes'

class PieceAxisValueConstantValue(PlainAxisValueConstantValue, _DeferredModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)

class PieceAxisValueLinearValue(PlainAxisValueLinearValue, _DeferredModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)

class PieceAxisValueListValue(PlainAxisValueListValue, _DeferredModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)

class PieceAxisValuePiecesValue(PlainAxisValuePiecesValue, _DeferredModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)

class PieceAxisValueLookupValue(PlainAxisValueLookupValue, _DeferredModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)

class PieceAxisValueSumValue(PlainAxisValueSumValue, _DeferredModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    reason: str | None = Field(default=None)
    'Why it is known like that: what it was worked out from, or where it was taken from'
    values: tuple[AddedAxisValue, ...]
    'What is added'
PieceAxisValue = PieceAxisValueConstantValue | PieceAxisValueLinearValue | PieceAxisValueListValue | PieceAxisValuePiecesValue | PieceAxisValueLookupValue | PieceAxisValueSumValue
'What a setting was, over the axes'

class AxisValueConstantValue(PlainAxisValueConstantValue, _DeferredModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)

class AxisValueLinearValue(PlainAxisValueLinearValue, _DeferredModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)

class AxisValueListValue(PlainAxisValueListValue, _DeferredModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)

class AxisValuePiecesWhere(_DeferredModel):
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    model_config = ConfigDict(frozen=True)

class AxisValuePieces(_DeferredModel):
    typename: Literal['Piece'] = Field(alias='__typename', default='Piece', exclude=True)
    where: tuple[AxisValuePiecesWhere, ...]
    'Which part'
    value: PieceAxisValue
    'What it was there, counted through the part'
    model_config = ConfigDict(frozen=True)

class AxisValuePiecesValue(PlainAxisValuePiecesValue, _DeferredModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    reason: str | None = Field(default=None)
    'Why it is known like that: what it was worked out from, or where it was taken from'
    pieces: tuple[AxisValuePieces, ...]
    'The parts'

class AxisValueLookupValue(PlainAxisValueLookupValue, _DeferredModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)

class AxisValueSumValue(PlainAxisValueSumValue, _DeferredModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    reason: str | None = Field(default=None)
    'Why it is known like that: what it was worked out from, or where it was taken from'
    values: tuple[AddedAxisValue, ...]
    'What is added'
AxisValue = AxisValueConstantValue | AxisValueLinearValue | AxisValueListValue | AxisValuePiecesValue | AxisValueLookupValue | AxisValueSumValue
'What a setting was, over the axes'

class StatedSettingsSettings(_DeferredModel):
    """One setting of a part, as a block held it"""
    typename: Literal['StatedSetting'] = Field(alias='__typename', default='StatedSetting', exclude=True)
    name: str
    'The setting, e.g. `power`'
    value: AxisValue
    'What it was'
    model_config = ConfigDict(frozen=True)

class StatedSettings(MikroFetchable, _DeferredModel):
    """One part's settings, as a block held them"""
    typename: Literal['HeldSettings'] = Field(alias='__typename', default='HeldSettings', exclude=True)
    part: ID
    "The part's id in `recordedWith`"
    kind: SettingsKind
    'What kind of part it is'
    settings: tuple[StatedSettingsSettings, ...]
    'How it was set. Empty: only that it was used, a laser that was on'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_AddedAxisValue, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_AxisValue, _fragment_StatedSettings))
        name = 'StatedSettings'
        type = 'HeldSettings'

class Claim(MikroFetchable, _DeferredModel):
    """What the machine says its settings came to, and no part's setting: a flip angle, a magnification, a dose"""
    typename: Literal['Claim'] = Field(alias='__typename', default='Claim', exclude=True)
    kind: ClaimKind
    'What it claims'
    name: str | None = Field(default=None)
    'What the maker calls it, when it is an OTHER'
    of: str | None = Field(default=None)
    "What it is of, where the machine states several, e.g. 'whole body'"
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of the part it is about, if it is about one'
    value: AxisValue
    'What it says it was'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_AddedAxisValue, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_AxisValue, _fragment_Claim))
        name = 'Claim'
        type = 'Claim'

class RecordedBlockBase(_DeferredModel):
    """One block of a recording. They are listed as they were said, each before what is in it. A client that does not know a block's type says that there is something it cannot show"""
    index: int
    'Its place in the list'
    parent: int | None = Field(default=None)
    'The place of the block it is in. Null for the outermost'
    kind: BlockKind
    'What sort of block'
    where: tuple[KeptPositions, ...]
    'Only at these positions; empty: at all'
    at: AxisValue | None = Field(default=None)
    "When it began, counted from the start of what is around it. Of an MR sequence's pulses and readouts, the middle. Null: nobody said"

class RecordedBlockCatch(RecordedBlockBase):
    """Catch all class for RecordedBlockBase"""
    typename: str = Field(alias='__typename', exclude=True)
    "One block of a recording. They are listed as they were said, each before what is in it. A client that does not know a block's type says that there is something it cannot show"
    index: int
    'Its place in the list'
    parent: int | None = Field(default=None)
    'The place of the block it is in. Null for the outermost'
    kind: BlockKind
    'What sort of block'
    where: tuple[KeptPositions, ...]
    'Only at these positions; empty: at all'
    at: AxisValue | None = Field(default=None)
    "When it began, counted from the start of what is around it. Of an MR sequence's pulses and readouts, the middle. Null: nobody said"

class RecordedBlockRecordedGroup(RecordedBlockBase, _DeferredModel):
    """Several blocks as one"""
    typename: Literal['RecordedGroup'] = Field(alias='__typename', default='RecordedGroup', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    combined: Combination | None = Field(default=None)
    'How the reads in it that made the same data became one value. Null: nobody said, or none did'

class RecordedBlockRecordedHold(RecordedBlockBase, _DeferredModel):
    """Settings that were kept, for a `duration` or while everything in it ran"""
    typename: Literal['RecordedHold'] = Field(alias='__typename', default='RecordedHold', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    combined: Combination | None = Field(default=None)
    'How the reads in it that made the same data became one value. Null: nobody said, or none did'
    role: HoldRole | None = Field(default=None)
    'What it was for'
    settings: tuple[StatedSettings, ...]
    'What was held'
    stated: tuple[Claim, ...]
    "What the machine says came of that: a pulse's flip angle, a lens's magnification"
    duration: AxisValue | None = Field(default=None)
    'For how long. Null: as long as what is in it'

class RecordedBlockRecordedLoop(RecordedBlockBase, _DeferredModel):
    """Repeats what is in it"""
    typename: Literal['RecordedLoop'] = Field(alias='__typename', default='RecordedLoop', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    combined: Combination | None = Field(default=None)
    'How the reads in it that made the same data became one value. Null: nobody said, or none did'
    over: tuple[KeptPositions, ...]
    'The axes it runs over, the slowest first. Empty for a loop the data does not show'
    name: str | None = Field(default=None)
    'What a loop the data does not show is called; values in it can follow it'
    times: int | None = Field(default=None)
    'How often a loop the data does not show ran'
    ordered: bool
    'Whether it went from the first position to the last. False: nobody said'
    triggered_by: ID | None = Field(default=None, alias='triggeredBy')
    'The id in `recordedWith` of what each turn waited for. Null: nothing, or nobody said'
    every: AxisValue | None = Field(default=None)
    'From the start of one turn to the start of the next'
    starts: AxisValue | None = Field(default=None)
    "When each turn began, counted from the loop's start"

class RecordedBlockRecordedRead(RecordedBlockBase, _DeferredModel):
    """A detector making data"""
    typename: Literal['RecordedRead'] = Field(alias='__typename', default='RecordedRead', exclude=True)
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of what made the data. Null: nobody said'
    gives: tuple[str, ...]
    'The axes one readout makes at once'
    into: tuple[KeptPositions, ...]
    'Which positions it made'
    settings: tuple[StatedSettings, ...]
    'How it was set itself'
    stated: tuple[Claim, ...]
    'What the machine says came of that'
    duration: AxisValue | None = Field(default=None)
    'How long it took'
    measured_at: AxisValue | None = Field(default=None, alias='measuredAt')
    "When each readout really began, counted from the recording's `startedAt`"

class RecordedBlockRecordedReconstruction(RecordedBlockBase, _DeferredModel):
    """Around the reads that axes of the dataset were calculated from: the lines of an MR scan, the angles of a CT, the stripes of a SIM. The blocks in it name its raw `axes`, and not the ones that were calculated"""
    typename: Literal['RecordedReconstruction'] = Field(alias='__typename', default='RecordedReconstruction', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    axes: tuple[RawAxis, ...]
    'What was read, and what became of it'
    method: str | None = Field(default=None)
    'What the calculation is called'
    kernel: str | None = Field(default=None)
    'Which filter it used, as the machine names it'
    corrections: tuple[str, ...]
    'What it corrected on the way, as the machine names it'

class RecordedBlockRecordedRoutine(RecordedBlockBase, _DeferredModel):
    """Something that worked by itself: once, as an autofocus, or while everything in it ran, as a focus lock. What it did is only a description: nothing the server says of a position is worked out from it, or from its `steps`"""
    typename: Literal['RecordedRoutine'] = Field(alias='__typename', default='RecordedRoutine', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    name: str | None = Field(default=None)
    'What it is called'
    parts: tuple[ID, ...]
    'The ids in `recordedWith` of everything that took part'
    steps: tuple[int, ...]
    'Which of the blocks with it as their `parent` are how it worked, by `index`. The others ran while it did'
    description: str | None = Field(default=None)
    "How it was gone about, in somebody's own words"
    found: tuple[StatedSettings, ...]
    'What it came up with. Empty: nobody said, or nothing'
    duration: AxisValue | None = Field(default=None)
    'How long it took'

class RecordingBlocksBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class RecordingBlocksBaseRecordedGroup(RecordedBlockRecordedGroup, RecordingBlocksBase, _DeferredModel):
    typename: Literal['RecordedGroup'] = Field(alias='__typename', default='RecordedGroup', exclude=True)

class RecordingBlocksBaseRecordedHold(RecordedBlockRecordedHold, RecordingBlocksBase, _DeferredModel):
    typename: Literal['RecordedHold'] = Field(alias='__typename', default='RecordedHold', exclude=True)

class RecordingBlocksBaseRecordedLoop(RecordedBlockRecordedLoop, RecordingBlocksBase, _DeferredModel):
    typename: Literal['RecordedLoop'] = Field(alias='__typename', default='RecordedLoop', exclude=True)

class RecordingBlocksBaseRecordedRead(RecordedBlockRecordedRead, RecordingBlocksBase, _DeferredModel):
    typename: Literal['RecordedRead'] = Field(alias='__typename', default='RecordedRead', exclude=True)

class RecordingBlocksBaseRecordedReconstruction(RecordedBlockRecordedReconstruction, RecordingBlocksBase, _DeferredModel):
    typename: Literal['RecordedReconstruction'] = Field(alias='__typename', default='RecordedReconstruction', exclude=True)

class RecordingBlocksBaseRecordedRoutine(RecordedBlockRecordedRoutine, RecordingBlocksBase, _DeferredModel):
    typename: Literal['RecordedRoutine'] = Field(alias='__typename', default='RecordedRoutine', exclude=True)

class RecordingBlocksBaseCatchAll(RecordedBlockCatch, RecordingBlocksBase, _DeferredModel):
    """Catch all class for RecordingBlocksBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Recording(MikroFetchable, _DeferredModel):
    """How a dataset was recorded: what was held, repeated and read, and when. What nobody mentioned is not known; it was not necessarily off"""
    typename: Literal['Recording'] = Field(alias='__typename', default='Recording', exclude=True)
    id: ID
    'Its id'
    started_at: datetime | None = Field(default=None, alias='startedAt')
    'When it began; every time in it counts from here. Null: nobody said'
    ended_at: datetime | None = Field(default=None, alias='endedAt')
    'When it was over, as somebody said it. Null: nobody said'
    stated: tuple[Claim, ...]
    'What the machine says of the whole of it: a dose, what it calls its sequence. What it says of one hold or read is there'
    blocks: tuple[Annotated[RecordingBlocksBaseRecordedGroup | RecordingBlocksBaseRecordedHold | RecordingBlocksBaseRecordedLoop | RecordingBlocksBaseRecordedRead | RecordingBlocksBaseRecordedReconstruction | RecordingBlocksBaseRecordedRoutine, Field(discriminator='typename')] | RecordingBlocksBaseCatchAll, ...]
    'Its blocks, each before what is in it: a tree, by their `parent`'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_AddedAxisValue, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_AxisValue, _fragment_KeptPositions, _fragment_RawAxis, _fragment_StatedSettings, _fragment_Claim, _fragment_RecordedBlock, _fragment_Recording))
        name = 'Recording'
        type = 'Recording'

class GetRecordingQueryArrayDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    recorded_with: RecordedWith | None = Field(default=None, alias='recordedWith')
    'What it was recorded with: every part, and how they were connected. Null when nobody said, and on data computed from other data: ask what it was computed from'
    recording: Recording | None = Field(default=None)
    'How it was recorded: what was held, repeated and read, and when. Null when nobody said'
    model_config = ConfigDict(frozen=True)

class GetRecordingQuery(_DeferredModel):
    """ What a dataset was recorded with, and how."""
    array_dataset: GetRecordingQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_AddedAxisValue, _fragment_ElementConfig, _fragment_Nominal, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_AxisValue, _fragment_KeptPositions, _fragment_NominalBasis, _fragment_PathPiece, _fragment_RawAxis, _fragment_StatedSettings, _fragment_Claim, _fragment_LightPath, _fragment_Part, _fragment_RecordedBlock, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith, _fragment_Recording, 'query GetRecording($id: ID!) {\n  arrayDataset(id: $id) {\n    id\n    recordedWith {\n      ...RecordedWith\n      __typename\n    }\n    recording {\n      ...Recording\n      __typename\n    }\n    __typename\n  }\n}'))