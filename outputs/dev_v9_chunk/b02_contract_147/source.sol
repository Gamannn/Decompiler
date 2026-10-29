pragma solidity ^0.4.24;

contract DSDelegateInterface {

    function dsExecute(bytes _callData) external returns (bytes result);
}

contract DSAuthority {
    function canCall(
        address src, address dst, bytes4 sig
    ) public view returns (bool);
}

contract DSProxy {
    DSAuthority  public  authority;
    address      public  owner;
    DSDelegateInterface public resolver;
    event LogSetAuthority (address indexed authority);
    event LogSetOwner     (address indexed owner);
    modifier auth {
        require(isAuthorized(msg.sender, msg.sig));
        _;
    }
    modifier onlyPayloadSize(uint size) {
        assert(msg.data.length >= size + 4);
        _;
    }

    constructor(DSAuthority _authority) public {
        authority = _authority;
        emit LogSetAuthority(authority);
        owner = msg.sender;
        emit LogSetOwner(owner);
    }
    function isAuthorized(address src, bytes4 sig) internal view returns (bool) {
        if (src == address(this)) {
            return true;
        } else if (src == owner) {
            return true;
        } else if (authority == DSAuthority(0)) {
            return false;
        } else {
            return authority.canCall(src, this, sig);
        }
    }
    function setAuthority(DSAuthority newAuthority) public auth {
        authority = newAuthority;
        emit LogSetAuthority(newAuthority);
    }
    function setOwner(address newOwner) public auth {
        owner = newOwner;
        emit LogSetOwner(newOwner);
    }
    function setResolver(DSDelegateInterface _resolver) public auth {
        resolver = _resolver;
    }
    function execute(bytes _code) public payable auth returns (uint) {
        uint salt = uint(keccak256(abi.encodePacked(msg.sender, msg.value, msg.gas)));
        assembly {

            let ptr := mload(0x40)
            calldatacopy(ptr, 0, calldatasize)
            let result := create2(gas, ptr, calldatasize, salt)
            returndatacopy(ptr, 0, returndatasize)

            switch result

            case 0 { revert(ptr, returndatasize) }
            default { return(ptr, returndatasize) }
        }
    }
    function execute(bytes _code, bytes _args) public payable auth returns (uint) {
        uint salt = uint(keccak256(abi.encodePacked(msg.sender, msg.value, msg.gas)));
        assembly {

            let ptr := mload(0x40)
            calldatacopy(ptr, 0, calldatasize)
            let result := create2(gas, add(_code, 0x20), mload(_code), salt)
            returndatacopy(ptr, 0, returndatasize)

            switch result

            case 0 { revert(ptr, returndatasize) }
            default { return(ptr, returndatasize) }
        }
    }
    function execute(address _addr, bytes _code, bytes _args) public payable auth returns (uint) {
        uint salt = uint(keccak256(abi.encodePacked(msg.sender, msg.value, msg.gas)));
        assembly {

            let ptr := mload(0x40)
            calldatacopy(ptr, 0, calldatasize)
            let result := create2(gas, add(_code, 0x20), mload(_code), salt)
            returndatacopy(ptr, 0, returndatasize)

            switch result

            case 0 { revert(ptr, returndatasize) }
            default { return(ptr, returndatasize) }
        }
    }
    function () public payable {
        if (msg.data.length < 4) {
            return;
        }
        bytes4 sig = bytes4(msg.data);

        if (sig != bytes4(keccak256("execute(bytes)"))
            && sig != bytes4(keccak256("execute(address,bytes)"))) {
            return;
        }

        bool ok;
        bytes memory res;
        assembly {
            let ptr := mload(0x40)
            calldatacopy(ptr, 0, calldatasize)
            let result := delegatecall(sub(gas, 10000), resolver, ptr, calldatasize, 0, 0)
            returndatacopy(ptr, 0, returndatasize)

            switch result

            case 0 { revert(ptr, returndatasize) }
            default { ok := true; res := ptr }
        }
        require(ok);

        assembly {
            let ptr := mload(0x40)
            calldatacopy(ptr, 0, calldatasize)
            let result := delegatecall(sub(gas, 10000), res, ptr, calldatasize, 0, 0)
            returndatacopy(ptr, 0, returndatasize)

            switch result

            case 0 { revert(ptr, returndatasize) }
            default { return(0, returndatasize) }
        }
    }
}

