import re


def parse_version(value):
    if value is None:
        return None
    match = re.search(r"(\d+)\.(\d+)(?:\.(\d+))?", str(value))
    if not match:
        return None
    return tuple(int(x or 0) for x in match.groups())


def cuda_tag_version(tag):
    if not tag:
        return None
    match = re.match(r"cu(\d{2})(\d+)$", str(tag).lower())
    if not match:
        return None
    return (int(match.group(1)), int(match.group(2)), 0)


CUDA_MINIMUM_DRIVERS = {
    (12, 4): (550, 54, 14),
    (12, 1): (530, 30, 2),
    (12, 0): (525, 60, 13),
    (11, 8): (520, 61, 5),
    (11, 0): (450, 36, 6),
}


def minimum_driver_for_cuda(cuda_version):
    if not cuda_version:
        return None
    key = (cuda_version[0], cuda_version[1])
    if key in CUDA_MINIMUM_DRIVERS:
        return CUDA_MINIMUM_DRIVERS[key]
    matching = [cuda_key for cuda_key in CUDA_MINIMUM_DRIVERS if cuda_key[0] == key[0] and cuda_key <= key]
    if matching:
        return CUDA_MINIMUM_DRIVERS[max(matching)]
    return None


def finding(rule, severity, message, remediation=None):
    return {"rule": rule, "severity": severity, "message": message, "remediation": remediation}


def assess(driver=None, cuda=None, torch_version=None, torch_cuda=None):
    findings = []
    driver_v = parse_version(driver)
    cuda_v = parse_version(cuda)
    torch_cuda_v = cuda_tag_version(torch_cuda)
    if driver is not None and driver_v is None:
        findings.append(finding("CC001", "warning", "driver version could not be parsed", "Use the version shown by nvidia-smi."))
    if cuda is not None and cuda_v is None:
        findings.append(finding("CC002", "warning", "CUDA runtime version could not be parsed"))
    if driver_v and cuda_v:
        minimum = minimum_driver_for_cuda(cuda_v)
        if minimum is None:
            findings.append(finding("CC004", "warning", "no built-in minimum-driver data for CUDA {}.{}".format(cuda_v[0], cuda_v[1]), "Check NVIDIA's CUDA compatibility table for this exact release."))
        elif driver_v < minimum:
            findings.append(finding("CC003", "error", "driver {} is below the approximate minimum {} for CUDA {}.{}".format(".".join(map(str, driver_v)), ".".join(map(str, minimum)), cuda_v[0], cuda_v[1]), "Upgrade the NVIDIA driver or use an older CUDA-enabled framework build."))
    if torch_version and torch_cuda is None:
        findings.append(finding("CC007", "info", "PyTorch build type is unknown; no CUDA build tag supplied"))
    if torch_version and str(torch_cuda).lower() == "cpu":
        findings.append(finding("CC005", "error", "PyTorch appears to be a CPU-only build", "Install a CUDA-enabled PyTorch wheel for GPU inference."))
    if torch_cuda_v and cuda_v and torch_cuda_v[0] != cuda_v[0]:
        findings.append(finding("CC006", "warning", "PyTorch CUDA wheel major version differs from the system CUDA runtime", "This can still work when PyTorch bundles CUDA libraries, but verify with torch.cuda.is_available()."))
    return {"input": {"driver": driver, "cuda": cuda, "torch_version": torch_version, "torch_cuda": torch_cuda}, "parsed": {"driver": driver_v, "cuda": cuda_v, "torch_cuda": torch_cuda_v}, "ok": not any(x["severity"] == "error" for x in findings), "findings": findings}
