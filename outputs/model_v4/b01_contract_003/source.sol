pragma solidity ^0.5.16;

contract BurnableDGD {
    function burn(address _from, uint256 _amount) external;
}

contract NanoDGD {
    uint256 public weiPerNanoDGD;
    bool public isInitialized;
    address payable public owner;
    BurnableDGD private dgdTokenContract;
    event Initialized(bool success);
    modifier onlyOwner() {
        require(msg.sender == owner, "only owner");
        _;
    }

    function init(uint256 _weiPerNanoDGD, address payable _owner) public onlyOwner returns (bool success) {
        require(!isInitialized, "contract is already initialized");

        require(_weiPerNanoDGD > 0, "rate cannot be zero");

        require(_owner != address(0), "owner cannot be zero address");

        weiPerNanoDGD = _weiPerNanoDGD;
        isInitialized = true;
        return true;
    }
    function () external payable {}
    function dgdTokenContract() public view returns (BurnableDGD) {
        return dgdTokenContract;
    }
}

// dropped 1 malformed fragment(s) from the model output
