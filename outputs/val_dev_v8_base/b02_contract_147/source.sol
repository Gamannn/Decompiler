pragma solidity ^0.4.24;

contract DSAuthority {
    function canCall(
        address src, address dst, bytes4 sig
    ) public view returns (bool);
}

contract Resolver {

    function resolve(bytes32 name) public view returns (address);

    function delegatecallResolve(bytes32 name, bytes calldata data) external payable returns (bytes32 result);
}

contract DSProxy {
    DSAuthority  public  authority;
    address      public  owner;
    address      public  resolver;
    event  AuthorisedCall(
        address src,
        address dst,
        bytes4 sig,
        bytes data
    );
    modifier auth {
        require(isAuthorized(msg.sender, msg.sig));
        _;
    }
    modifier loggedAuth {
        require(isAuthorized(msg.sender, msg.sig));
        emit AuthorisedCall(msg.sender, msg.sender, msg.sig, msg.data);
        _;
    }
    modifier logged {
        emit AuthorisedCall(msg.sender, msg.sender, msg.sig, msg.data);
        _;
    }
    event LogSetOwner(address indexed owner);

    function isAuthorized(address src, bytes4 sig) internal view returns (bool) {
        if (src == owner) {
            return true;
        } else if (authority == DSAuthority(0)) {
            return false;
        } else {
            return authority.canCall(src, this, sig);
        }
    }
    function setOwner(address owner_)
        public
        loggedAuth
    {
        owner = owner_;
        emit LogSetOwner(owner);
    }
    function setResolver(address res) public loggedAuth {
        resolver = res;
    }
    function setAuthority(DSAuthority authority_)
        public
        loggedAuth
    {
        authority = authority_;
        emit LogSetAuthority(authority);
    }
    function () external payable {
        if (msg.data.length == 0) revert();
        address target = Resolver(resolver).resolve(keccak256(abi.encodePacked(msg.data)));
        assembly {
            let ptr := mload(0x40)
            calldatacopy(ptr, 0, calldatasize)
            let result := delegatecall(gas, target, ptr, calldatasize, 0, 0)
            let size := returndatasize
            returndatacopy(ptr, 0, size)

            switch result
            case 0 { revert(ptr, size) }
            default { return(ptr, size) }
        }
    }
}

