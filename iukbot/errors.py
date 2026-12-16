class IUKBOTError(Exception):
    pass


class ScanError(IUKBOTError):
    pass


class ValidationError(IUKBOTError):
    pass


class ConfigLoadError(IUKBOTError):
    pass


class HttpCompareError(IUKBOTError):
    pass


class DirectoryCreationError(IUKBOTError):
    pass


class DirectoryDeletionError(IUKBOTError):
    pass


class NTLMError(IUKBOTError):
    pass


class InteractshError(IUKBOTError):
    pass


class WordlistError(IUKBOTError):
    pass


class PresetNotFoundError(IUKBOTError):
    pass


class EnableModuleError(IUKBOTError):
    pass


class EnableFlagError(IUKBOTError):
    pass


class IUKBOTArgumentError(IUKBOTError):
    pass


class PresetConditionError(IUKBOTError):
    pass


class PresetAbortError(PresetConditionError):
    pass


class WebError(IUKBOTError):
    pass


class DNSError(IUKBOTError):
    pass


class ExcavateError(IUKBOTError):
    pass


class ASNResolutionError(IUKBOTError):
    pass
