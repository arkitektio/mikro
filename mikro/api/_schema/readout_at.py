from datetime import datetime
from kanne.scalars import Duration, GenericQuantity
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_ElementConfig, _fragment_Imaging, _fragment_LightPath, _fragment_Nominal, _fragment_NominalBasis, _fragment_PathPiece, _fragment_ReadoutAt, _fragment_SettingAt
from .enums import ClaimKind, HeldRelation, HoldRole, InstrumentElementKind, KnownBy
from .imaging import Imaging
from .light_path import LightPath

class SettingAtLookup(_DeferredModel):
    """A position in an array dataset"""
    typename: Literal['LookupPosition'] = Field(alias='__typename', default='LookupPosition', exclude=True)
    dataset: ID
    "The array dataset's id"
    axes: tuple[str, ...]
    'Its axes'
    indices: tuple[int, ...]
    'The position along each of them'
    model_config = ConfigDict(frozen=True)

class SettingAt(MikroFetchable, _DeferredModel):
    """What something was at one position. One of its values is filled, unless it `needs` another axis, is held in a `lookup`, or nobody knows"""
    typename: Literal['SettingAt'] = Field(alias='__typename', default='SettingAt', exclude=True)
    name: str
    'The setting, e.g. `power`'
    quantity: GenericQuantity | None = Field(default=None)
    'With its unit'
    number: float | None = Field(default=None)
    'A number without a unit'
    text: str | None = Field(default=None)
    'A name'
    flag: bool | None = Field(default=None)
    'Yes or no'
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known: a SUM no better than the least sure of its parts. Null when nobody said, or its parts are SET and MEASURED'
    reason: str | None = Field(default=None)
    'Why it is known like that'
    needs: tuple[str, ...]
    'The axes the position left out and it changes along'
    lookup: SettingAtLookup | None = Field(default=None)
    'Where to read it, when an array dataset holds it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_SettingAt
        name = 'SettingAt'
        type = 'SettingAt'

class ReadoutAtHeld(_DeferredModel):
    """How one block held a part, seen from a read"""
    typename: Literal['HeldAt'] = Field(alias='__typename', default='HeldAt', exclude=True)
    block: int
    "The place of the block that held it in the recording's `blocks`"
    part: ID
    "The part's id in `recordedWith`"
    kind: InstrumentElementKind
    'What kind of part it is'
    relation: HeldRelation
    'How it stands to the read'
    role: HoldRole | None = Field(default=None)
    'What it was for'
    until_read: Duration | None = Field(default=None, alias='untilRead')
    "From when it began to when the read did, the first time. For pulses and echoes from middle to middle, and of the reads an image was calculated from, to the one of the middle of the frequencies: of an EXCITATION that is TE, and an INVERSION's less that is TI. Negative: it began after the read. Null: nobody said"
    duration: SettingAt | None = Field(default=None)
    'For how long. Null: as long as what is in the block'
    settings: tuple[SettingAt, ...]
    'How it was set, less what a block closer to the read holds differently. Empty: only that it was used'
    model_config = ConfigDict(frozen=True)

class ReadoutAtStated(_DeferredModel):
    """What the machine said its settings came to, for a read"""
    typename: Literal['StatedAt'] = Field(alias='__typename', default='StatedAt', exclude=True)
    kind: ClaimKind
    'What it claims'
    name: str | None = Field(default=None)
    'What the maker calls it, when it is an OTHER'
    of: str | None = Field(default=None)
    'What it is of, where the machine states several'
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of the part it is about, if it is about one'
    block: int | None = Field(default=None)
    "The place in the recording's `blocks` of the hold or read it is of. Null: of the whole recording"
    relation: HeldRelation
    'How what it is of stands to the read'
    value: SettingAt
    'What it says it was, here'
    model_config = ConfigDict(frozen=True)

class ReadoutAt(MikroFetchable, _DeferredModel):
    """One read that made a position, and what was so meanwhile"""
    typename: Literal['ReadoutAt'] = Field(alias='__typename', default='ReadoutAt', exclude=True)
    block: int
    "The read's place in the recording's `blocks`"
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of what made the data. Null: nobody said'
    start: datetime | None = Field(default=None)
    'When it began; the first time, if a loop the data does not show repeated it. Null when nobody said, or the position leaves out an axis it needs'
    end: datetime | None = Field(default=None)
    'When it was over, the last time. Null when nobody said'
    after: Duration | None = Field(default=None)
    "How long after the recording's start it began, whether or not anyone said when that was"
    duration: SettingAt | None = Field(default=None)
    'How long one readout took'
    needs: tuple[str, ...]
    'The axes the position left out along which this read made only some positions'
    unsaid: tuple[str, ...]
    'The axes nobody said how it went through'
    calculated: tuple[str, ...]
    'The axes whose values were calculated from this read together with others, by a RECONSTRUCTION around it. Along them no value is of this read alone'
    held: tuple[ReadoutAtHeld, ...]
    'What was held, the closest to the read first'
    stated: tuple[ReadoutAtStated, ...]
    'What the machine said that came to, the closest to the read first and what it said of the whole recording last, less what is stated differently closer to the read'
    light_path: LightPath | None = Field(default=None, alias='lightPath')
    'What the light met on its way to this read, each element as it was set: worked out from what was held around it and together with it. Null when no light path recorded it, or nothing was used'
    imaging: tuple[Imaging, ...]
    'What the detector saw -- magnification, pixel at the sample, resolution -- calculated from `lightPath`'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_ElementConfig, _fragment_Nominal, _fragment_PathPiece, _fragment_Imaging, _fragment_LightPath, _fragment_SettingAt, _fragment_ReadoutAt))
        name = 'ReadoutAt'
        type = 'ReadoutAt'