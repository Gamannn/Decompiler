pragma solidity ^0.4.24;

contract DSAuthority {
    function canCall(
        address src, address dst, bytes4 sig
    ) public view returns (bool);
}

contract DSProxy {
    DSAuthority  public  authority;
    address      public  owner;
    address      public  resolver;
    event  AuthorisedCall(
        address indexed src,
        bytes4  indexed sig,
        address indexed tgt,
        bytes   data
    );
    modifier auth {
        require(isAuthorized(msg.sender, msg.sig));
        _;
    }
    modifier loggedAuth {
        require(isAuthorized(msg.sender, msg.sig));
        emit AuthorisedCall(msg.sender, msg.sig, this, msg.data);
        _;
    }
    modifier ownerOnly {
        assert(owner == msg.sender);
        _;
    }
    event OwnerChanged(address owner);
    event LogSetAuthority (DSAuthority authority);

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
        ownerOnly
    {
        owner = owner_;
        emit OwnerChanged(owner);
    }
    function setResolver(address res) public ownerOnly {
        resolver = res;
    }
    function setAuthority(DSAuthority authority_)
        public
        ownerOnly
    {
        authority = authority_;
        emit LogSetAuthority(authority);
    }
}


// dropped 1 malformed fragment(s) from the model output
