pragma solidity ^0.4.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

library ECRecovery {

    function recover(bytes32 hash, bytes sig) constant returns (address) {
        bytes32 r;
        bytes32 s;
        uint8 v;

        if (sig.length != 65) {
            return (address(0));
        }

        assembly {
            r := mload(add(sig, 32))
            s := mload(add(sig, 64))
            v := byte(0, mload(add(sig, 96)))
        }

        if (v < 27) {
            v += 27;
        }

        if (v != 27 && v != 28) {
            return (address(0));
        } else {

            bytes memory prefix = "\x19Ethereum Signed Message:\n32";
            hash = sha3(prefix, hash);
            return ecrecover(hash, v, r, s);
        }
    }

}

contract Swap {
    address public owner;
    string constant public VERSION = "0.3.1";
    Status public status = Status.ACTIVE;
    mapping (address => bool) oracles;
    AssetType public ASSET_TYPE;
    enum Status { ACTIVE, CLOSED }
    enum AssetType { ERC20, ETH }
    event LogCreate(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetData,
        bytes32 _secretHash,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    );
    event LogClaim(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetData,
        bytes32 _secret
    );
    event LogRelease(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetData
    );
    event LogReturnFunds(
        address indexed _buyer,
        address indexed _seller,
        address indexed _oracle,
        bytes _assetData
    );
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyOracle() {
        require(oracles[msg.sender]);
        _;
    }

    function create(
        address _buyer,
        bytes _assetData,
        bytes32 _secretHash,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) public payable onlyOracle returns (bool success) {
        require(status == Status.ACTIVE);
        require(oracles[msg.sender]);

        bytes32 secret = keccak256(_buyer, msg.sender, this, _assetData, _secretHash);

        address assetContract = getAddressFromBytes(_assetData);
        require(assetContract != address(0));

        require(ASSET_TYPE == AssetType.ETH || SafeMath.sub(this.balance, msg.value) == 0);

        uint32 swapId = getNextSwapId(assetContract);
        swaps[swapId] = true;

        LogCreate(
            _buyer,
            msg.sender,
            assetContract,
            _assetData,
            _secretHash,
            _v,
            _r,
            _s
        );

        return true;
    }
    function getAddressFromBytes(bytes _data) internal pure returns (address addr) {
        assembly {
            let ptr := mload(0x40)
            calldatacopy(ptr, add(_data, 0x20), 32)
            addr := mload(ptr)
        }
    }
    function getNextSwapId(address _assetContract) internal returns (uint32 id) {
        require(swaps[id] == false);
        while (swaps[id]) {
            id++;
        }
        return id;
    }
    function setStatus(Status _status) external onlyOwner {
        LogSetStatus(status, _status);
        status = _status;
    }
    function LogSetStatus(Status oldStatus, Status newStatus);
    function revokeOracle(address _oldOracle) external onlyOwner {
        delete oracles[_oldOracle];
    }
    function setBuyer(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _secretHash
    )
        public
    {
        require(status >= Status.ACTIVE, "invalid current status");
        require(_buyer != msg.sender, "only the seller can call this");

        bytes32 secretHash = sha3(_buyer, _seller, _oracle, _assetData, _secretHash);

        validateLock(secretHash, _buyer);
        validateSecret(secretHash, _seller);

        delete swapStatuses[secretHash];
        swapStatuses[secretHash] = true;

        LogCreate(_buyer, _seller, _oracle, _assetData, _secretHash, 27, "", "");
    }
    function validateLock(bytes32 _secretHash, address _buyer) private {
        require(swapStatuses[_secretHash] == false, "swap already claimed or invalid");
    }
    function validateSecret(bytes32 _secretHash, address _seller) private {
        require(swapStatuses[_secretHash] == true, "swap already exists");
    }
    function getSwapStatus(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _secretHash
    )
        returns (uint32)
    {
        return swapStatus(_buyer, _seller, _oracle, _assetData, _secretHash);
    }
    function swapStatus(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _secretHash
    )
        private
        returns (uint32)
    {
        return hashToUint32(keccak256(this, _buyer, _seller, _oracle, _assetData, _secretHash));
    }
    function hashToUint32(bytes32 _hash)
        pure
        internal
        returns (uint32)
    {
        return uint32(uint256(_hash));
    }
    function release(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _secretHash
    )
        public
    {
        require(status != Status.CLOSED);
        require((msg.sender == _buyer || msg.sender == _oracle || oracles[msg.sender]));
        address buyer;
        address seller;
        address oracle;
        bytes memory assetData;
        bytes32 secretHash;
        (buyer, seller, oracle, assetData, secretHash) = getSwapStatus(_buyer, _seller, _oracle, _assetData, _secretHash);

        if (!validate(buyer, seller)) {
            throw;
        }

        if (msg.sender == _buyer) {
            LogRelease(buyer, seller, oracle, assetData);
        } else {
            LogRelease(buyer, seller, oracle, assetData);
        }
    }
    function validate(address _buyer, address _seller) private returns(bool) {
        require(bytes32(assetBalance(_seller)) > 0, "failed to send asset to receiver");
        return true;
    }
    function assetBalance(address _owner) private returns(uint) {
        return ERC20Lib.assetBalance(ASSET_TYPE, _owner);
    }
    function returnFunds(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _secretHash
    )
        public
    {
        require(status >= Status.ACTIVE && status <= Status.CLOSED);

        require(
            msg.sender == _buyer ||
            msg.sender == _seller ||
            oracles[msg.sender]
        );

        address swapContract = getAddress(_buyer, _seller, _oracle, _assetData, _secretHash);

        checkSwapStatus(swapContract);

        if (msg.sender == _buyer) {
            LogReturnFunds(_buyer, _seller, _oracle, _assetData);
        } else {
            LogReturnFunds(_buyer, _seller, _oracle, _assetData);
        }

        delete swaps[swapContract];

        sendFunds(_buyer, assetBalance(swapContract));
    }
    function getAddress(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _secretHash
    )
        pure
        internal
        returns (address)
    {
        return address(sha3(
            _buyer,
            _seller,
            _oracle,
            keccak256(_assetData),
            _secretHash
        ));
    }
    function checkSwapStatus(address _swapContract)
        internal
    {

        require(swaps[_swapContract].status > Swap.Status.INITIALIZE &&
                swaps[_swapContract].status < Swap.Status.RELEASED &&
                swaps[_swapContract].status != Swap.Status.CLAIMED);

        require(now > swaps[_swapContract].expirationTime);
    }
    function sendFunds(address _to, uint256 _amount)
        internal
        returns (bool)
    {
        return _to.send(balanceOf(_to, _amount));
    }
    function balanceOf(address _owner, uint256 _balance)
        view
        internal
        returns (uint256)
    {
        return _balance;
    }
    function assetAmount(address _swapContract)
        view
        internal
        returns (uint256)
    {
        return assetBalance(_swapContract);
    }
    function approveOracle(address _oracle) external onlyOwner {
        oracles[_oracle] = true;
    }
    function claim(
        address _buyer,
        address _seller,
        address _oracle,
        bytes _assetData,
        bytes32 _secretHash,
        uint8 _v,
        bytes32 _r,
        bytes32 _s
    ) public {
        require(status >= Status.ACTIVE, "invalid current status");
        require(msg.sender == _oracle || oracles[msg.sender], "only the oracle can call this");

        bytes32 secretHash = keccak256(_assetData);

        bytes32 swapSecretHash = keccak256(this, _buyer, _seller, secretHash, _secretHash);
        uint32 swapExpiryTime = now + 7 days;

        address signer = ECRecovery.recover(swapSecretHash, msg.vrs());

        require(signer == _oracle, "invalid recovery signature");

        bytes32 buyerSecretHash = keccak256(_buyer, _assetData);
        bytes32 sellerSecretHash = keccak256(_seller, _assetData);

        if (oracles[swapExpiryTime] == 0) {
            oracles[swapExpiryTime] = 1;
            LogClaim(_buyer, _seller, _oracle, _assetData, _secretHash);
        } else {
            checkSwapStatus(swapExpiryTime, buyerSecretHash, sellerSecretHash);
            delete oracles[swapExpiryTime];
        }
    }
    function checkSwapStatus(
        uint32 _expiryTime,
        bytes32 _buyerSecretHash,
        bytes32 _sellerSecretHash
    ) private {
        require(oracles[_expiryTime] == 0, "swap already claimed or invalid");

        oracles[_expiryTime] = 1;
    }
}

