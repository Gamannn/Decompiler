pragma solidity ^0.4.11;

contract Resolver {
    function lookup(bytes32 node, bytes32 key) constant returns(bytes32);
}

contract Authorizable {
    address public authority;
    modifier onlyAuthorized() {
        if (!isAuthorized(msg.sender)) throw;
        _;
    }
    function isAuthorized(address addr) view internal returns(bool) {
        return addr == address(authority);
    }
}

contract ResolverRegistrar is Authorizable, Ownable {
    Resolver public resolver;
    address public owner;
    event ResolverChanged(bytes32 indexed node, address resolver);
    modifier onlyAuthorizer() {
        if (!isAuthorized(msg.sender)) throw;
        _;
    }
    modifier onlyOwnerOrAuthorizer() {
        if (!(msg.sender == owner || isAuthorized(msg.sender))) throw;
        _;
    }
}

contract Ownable {
    address public owner;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function transferOwnership(address newOwner) onlyOwner public {
        require(newOwner != address(0));
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function setOwner(address _owner) onlyOwnerOrAuthorizer public {
        owner = _owner;
        emit OwnershipTransferred(msg.sender, _owner);
    }
    function setResolver(address _resolver) onlyOwnerOrAuthorizer public {
        resolver = Resolver(_resolver);
    }
    function setAuthority(address addr) onlyOwner public {
        authority = addr;
        emit AuthorityChanged(addr);
    }
    function () payable {
        if (msg.data.length > 0) throw;
        var result = resolver.lookup(
            sha3_256(sha3_256("\x01"), msg.sender),
            sha3("owner")
        );
        assembly {
            let codehash := extcodesize(result)
            if eq(codehash, 0) { revert(0, 0) }
            let datasize := calldatasize
            let datacopy := mload(0x40)
            calldatacopy(datacopy, 0x0, datasize)
            let returndatacopy := mload(0x40)
            let success := delegatecall(gas, result, datacopy, datasize, 0, returndatacopy)
            let returndatasize := returndatasize
            switch success
                case 0 { revert(returndatacopy, returndatasize) }
                default { return(returndatacopy, returndatasize) }
        }
    }
}
