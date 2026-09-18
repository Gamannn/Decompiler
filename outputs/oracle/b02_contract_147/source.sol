pragma solidity ^0.5.8;

contract EtherRouter {
    DSAuthority  public  authority;
    address      public  owner;
    Resolver public resolver;
    event LogSetAuthority (address indexed authority);
    event LogSetOwner     (address indexed owner);
    modifier auth {
        require(isAuthorized(msg.sender, msg.sig), "ds-auth-unauthorized");
        _;
    }

    function setOwner(address owner_)
        public
        auth
    {
        owner = owner_;
        emit LogSetOwner(owner);
    }
    function setResolver(address _resolver) public
    auth
    {
      resolver = Resolver(_resolver);
    }
    function setAuthority(DSAuthority authority_)
        public
        auth
    {
        authority = authority_;
        emit LogSetAuthority(address(authority));
    }
    function() external payable {
      if (msg.sig == 0) {
        return;
      }

      address destination = resolver.lookup(msg.sig);

      assembly {
        let size := extcodesize(destination)
        if eq(size, 0) { revert(0,0) }

        calldatacopy(mload(0x40), 0, calldatasize)
        let result := delegatecall(gas, destination, mload(0x40), calldatasize, mload(0x40), 0)

        returndatacopy(mload(0x40), 0, returndatasize)
        switch result
        case 1 { return(mload(0x40), returndatasize) }
        default { revert(mload(0x40), returndatasize) }
      }
    }
}
